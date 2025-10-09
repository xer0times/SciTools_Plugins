import understand
import sys
import csv
from collections import defaultdict
from collections import Counter

db = understand.Db
functions_leopard = defaultdict(list)

class VMFunction:
    # Vulnerability Metrics of a Function
    def __init__(self) -> None:
        self.v1 = 0 # Number of parameter variables
        self.v2 = 0 # Number of variables as parameters for callee function
        self.v3 = 0 # Number of pointer arithmetic
        self.v4 = 0 # Number of variables involved in pointer arithmetic
        self.v5 = 0 # Max pointer arithmetic a variable is involved in
        self.v6 = 0 # Number of nested control structures
        self.v7 = 0 # Maximum nesting level of control structures
        self.v8 = 0 # Maximum of control-dependent control structures
        self.v9 = 0 # Maximum of data-dependent control structures
        self.v10 = 0 # Number of if structures without else
        self.v11 = 0 # Number of variables involved in control predicates
    
    @property    
    def score(self):
        #adding up all the metric values
        result = self.v1 + self.v2 + self.v3 + self.v4
        result += self.v5 + self.v6 + self.v7 + self.v8
        result += self.v9 + self.v10 + self.v11
        return result

class CMFunction:
    # Complexity Metrics of a Function
    def __init__(self) -> None:
        self.c1 = 0  # Cyclomatic complexity
        self.c2 = 0  # Numebr of loops
        self.c3 = 0  # Numebr of nested loops
        self.c4 = 0  # Maximum nesting level of loops

    @property
    def score(self):    
        # adding up all the metric values
        return self.c1 + self.c2 + self.c3 + self.c4

class LEOPARD:
    def __init__(self) -> None:
        self.vm = VMFunction()
        self.cm = CMFunction()
        self.function_ent = understand.Ent()
        self.file_name = None

# ----------------------------------------------------------------------------------
def remove_duplicates_items(lst):
    seen = set()
    return [x for x in lst if not (x in seen or seen.add(x))]

def get_local_variables_ref_lines(func : understand.Ent, without_inline=False):
    # without for/loop inline variable defining
    start, end = get_start_end_line_number(func)
    ref_lines = {}
    for ent in func.ents('','Local Object ~Static'):
        tmp_lines = []
        ref_define_line = 0
        ref_init_line = 0
        for ref in ent.refs():
            if ref.kind().name().lower() in ['use', 'modify'] :
                if start <= ref.line() <= end: 
                    tmp_lines.append(ref.line())
            if without_inline :
                if ref.kind().name().lower() in ['define']:
                    ref_define_line = ref.line()
                elif ref.kind().name().lower() in ['init', 'assign']:
                    ref_init_line = ref.line()
                if ref_define_line and (ref_define_line == ref_init_line) and (ref_define_line in tmp_lines):
                    tmp_lines = []
                    continue
        if len (tmp_lines):
            ref_lines[f'{ent.name()}_{ent.id()}'] = remove_duplicates_items(tmp_lines)

    return ref_lines

def get_func_inputs_ref_lines(func : understand.Ent, with_local_vars=True):
    result = {}
    ref_lines = []
    start, end = get_start_end_line_number(func)
    # entKindString = 'parameter,object' if with_local_vars else 'parameter'
    for ent in func.ents('','parameter'):
        for ref in ent.refs():
            if ref.kind().name().lower().find('define') == -1 :
                if start <= ref.line() <= end:
                    ref_lines.append(ref.line())

        if len(ref_lines):
            result[f'{ent.name()}_{ent.id()}'] = remove_duplicates_items(ref_lines)

    return result

def get_start_end_line_number(func : understand.Ent):
    refs = func.refs('','function')
    start = 0
    for ref in refs:
        if ref.ent().name() == func.name() :
            start = ref.line()
            break
    end = start + func.metric(['CountLine'])['CountLine']

    return start,end

def get_c_cpp_files():
    result = []
    for file in db.ents('file ~header'):
        if file.language().lower() in ('c', 'c++'):
            result.append(file)
    return result

def get_c_cpp_functions(source_file : understand.Ent):
    result = []
    for func in source_file.ents('','function ~unresolved ~volatile ~template ~interface'):
        result.append(func)
    return result

def calc_v2(func : understand.Ent, ref_lines):
    # Number of variables as parameters for callee function
    result = 0

    def find(ref_lines, num):
        res = 0
        for _, values in ref_lines.items():
            if num in values:
                res += 1
        return res
    
    for ref in func.refs(''):
        if ref.ent().kind().name() in ['Function']:
            if ref.isforward() and ref.kindname().lower() in ['call']:
                # print(f'call line : {ref.line()}')
                result += find (ref_lines, ref.line())
                # for callee_input_var in ref.ent().refs('value'):
                #     for assigned_by in callee_input_var.ent().refs('assign'):
                #         print(assigned_by.ent().name())
                #         print(func.name())
                #         if assigned_by.ent().parent().name() == func.name():
                #             result += 1
    return result

def calc_v3_v4_v5(func : understand.Ent):
    # 3: Number of pointer arithmetic
    # 4: Number of variables involved in pointer arithmetic
    # 5: Max pointer arithmetic a variable is involved in

    POINTER_REF_KINDS = set([
        "Pointer", "Ref Parameter", "Reference Function",
    ])

    def is_unary_deref(lex, prev_lex):
        if lex is None or lex.text() != "*":
            return False
        if prev_lex is None:
            return True
        prev = prev_lex.text()
        if prev.isidentifier() or prev.isdigit() or prev == ')':
            return False
        return True

    def resolve_identifier_ent(db, identifier, filename, start_line, end_line):
        candidates = db.lookup(identifier) or []
        for e in candidates:
            kind = (e.kindname() or "").lower()
            if not any(k in kind for k in ("variable", "field", "member", "parameter")):
                continue
            # prefer an entity that has a ref inside this function's lines in the same file
            for r in e.refs():
                rf = r.file()
                if not rf:
                    continue
                if rf.longname() != filename:
                    continue
                rline = r.line()
                if rline and start_line <= rline <= end_line:
                    return e
        # fallback: return first reasonable candidate
        for e in candidates:
            kind = (e.kindname() or "").lower()
            if any(k in kind for k in ("variable", "field", "member", "parameter")):
                return e
        return None
    try:
        refs = func.refs()
        define_ref = func.refs("define")[0]
        start_line = define_ref.line()
        end_ref = func.refs("end")[0]
        end_line = end_ref.line()
        file_ent = define_ref.file()
        filename = file_ent.longname()
        lexer = db.lexer(filename)
        lexemes = lexer.lexemes(start_line, end_line)
    except :
        return 0,0,0
    
    var_counts = Counter()
    total_pointer_ops = 0

    # helper to resolve entity from a lexeme (first try lexeme.ref(), then name-based resolver)
    def ent_from_lex(lex):
        if not lex:
            return None
        try:
            lref = lex.ref()
        except Exception:
            lref = None
        if lref and lref.ent():
            return lref.ent()
        txt = lex.text()
        if txt and txt.isidentifier():
            return resolve_identifier_ent(db, txt, filename, start_line, end_line)
        return None

    # 1) count pointer-style Ref kinds that Understand provided
    for r in refs:
        kname = r.kindname() or ""
        if kname in POINTER_REF_KINDS:
            total_pointer_ops += 1
            ref_ent = r.ent()
            if ref_ent:
                var_counts[ref_ent.longname()] += 1

    # 2) lexical scan
    for i, lx in enumerate(lexemes):
        txt = lx.text()
        prev = lexemes[i - 1] if i > 0 else None
        nxt = lexemes[i + 1] if i + 1 < len(lexemes) else None

        if txt == "->":
            total_pointer_ops += 1
            left_ent = ent_from_lex(prev)
            if left_ent:
                var_counts[left_ent.longname()] += 1
            continue

        if txt in ("++", "--"):
            total_pointer_ops += 1
            candidate = ent_from_lex(prev) or ent_from_lex(nxt)
            if candidate:
                var_counts[candidate.longname()] += 1
            continue

        if txt in ("+=", "-="):
            total_pointer_ops += 1
            ent_left = ent_from_lex(prev)
            if ent_left:
                var_counts[ent_left.longname()] += 1
            continue

        if txt in ("+", "-"):
            left_is_id = prev and prev.text().isidentifier()
            right_is_id = nxt and nxt.text().isidentifier()
            left_is_num = prev and (prev.text().isdigit() or prev.text().startswith("0x"))
            right_is_num = nxt and (nxt.text().isdigit() or (nxt.text().startswith("0x")))
            if (left_is_id and right_is_num) or (right_is_id and left_is_num) or (left_is_id and right_is_id):
                total_pointer_ops += 1
                if left_is_id:
                    ent_l = ent_from_lex(prev)
                    if ent_l:
                        var_counts[ent_l.longname()] += 1
                if right_is_id:
                    ent_r = ent_from_lex(nxt)
                    if ent_r:
                        var_counts[ent_r.longname()] += 1
            continue

        # unary deref '*'
        if txt == "*" and is_unary_deref(lx, prev):
            total_pointer_ops += 1
            ent_n = ent_from_lex(nxt)
            if ent_n:
                var_counts[ent_n.longname()] += 1
            continue

        # array indexing a[b]
        if txt == "[":
            if prev and prev.text().isidentifier():
                total_pointer_ops += 1
                ent_prev = ent_from_lex(prev)
                if ent_prev:
                    var_counts[ent_prev.longname()] += 1
            continue

    unique_vars = len(var_counts)
    max_ops_for_var = max(var_counts.values()) if var_counts else 0

    return total_pointer_ops, unique_vars, max_ops_for_var

def calc_v6_v7_v8(func : understand.Ent):
    # 6: Number of nested control structures
    # 7: Maximum nesting level of control structures
    # 
    # 8: Maximum of control-dependent control structures
    # Control dependencies in a CDG typically represent situations
    # where the execution of one control structure (e.g., an if-statement) controls 
    # whether another control structure (e.g., another if-statement or loop) is executed.

    pair_nested_ctrl_structure = 0
    max_nesting_level = 0
    current_nesting_level = 0
    cfg = func.control_flow_graph()
    if cfg:
        for node in cfg.nodes():
            kind = node.kind().lower()
            if kind in ['if', 'while-for', 'loop', 'while', 'for','do-while', 'try-catch', 'try-else', 'goto']:
                if current_nesting_level > 0:
                    pair_nested_ctrl_structure += 1

                current_nesting_level +=1
                max_nesting_level = max(current_nesting_level, max_nesting_level)
            elif kind in ['end-loop', 'end-try', 'end-while', 'end-if', 'end-for', 'end-do-while']:
                current_nesting_level -= 1

    return (pair_nested_ctrl_structure, max_nesting_level, max_nesting_level+1)

def calc_v9_v11(func : understand.Ent, merged_ref_lines):
    # 9: Maximum of data-dependent control structures
    # Maximum number of CtrlStrcuture that depends on a variable
    # Identifies nodes representing control structures (conditions).
    # Analyzes whether these control structures involve the same variables.
    # Retrieves variable declarations within specific functions, examining their usage and definition relationships
    # 
    # 11: Number of variables involved in control predicates

    var_with_refs = defaultdict(list)

    def find(ref_lines, ctrl_structure):
        for key, values in ref_lines.items():
            for num in ctrl_structure:
                if num in values:
                    var_with_refs[key].append(num)

    cfg = func.control_flow_graph()
    if cfg:
        for node in cfg.nodes():
            kind = node.kind().lower()
            if kind in ['if', 'while-for', 'loop', 'while', 'for','do-while', 'try-catch', 'try-else', 'goto']:
                ctrl_structure = list(range(node.line_begin(), node.line_end()+1))
                find(merged_ref_lines, ctrl_structure)
    
    max_length = 0
    for key, value in var_with_refs.items():
        if len(value) > max_length:
            max_length = len(value)

    return max_length, len(var_with_refs.keys())

def calc_v10(func : understand.Ent):
    # Number of if structures without else
    if_count = 0
    else_count = 0
    cfg = func.control_flow_graph()
    if cfg:
        for node in cfg.nodes():
            if  node.kind().lower() in ['if']: # TODO: 'elseif'
                if_count += 1
            elif node.kind().lower() in ['else']:
                else_count += 1
    return if_count - else_count

def calc_c2_c3_c4(func : understand.Ent):
    loop_count = 0 # C2
    nested_loop_count = 0 # C3
    max_nesting_level = 0 # C4
    current_nesting_level = 0
    cfg = func.control_flow_graph()
    if cfg:
        for node in cfg.nodes():
            kind = node.kind().lower()
            if kind in ['while-for', 'loop', 'while', 'for','do-while']:
                loop_count += 1
                
                if current_nesting_level > 0:
                    nested_loop_count += 1
                
                current_nesting_level +=1
                max_nesting_level = max(current_nesting_level, max_nesting_level)
            elif kind in ['end-loop', 'end-while', 'end-for', 'end-do-while']:
                current_nesting_level -= 1

    return (loop_count, nested_loop_count, max_nesting_level)

def calc_cc(func : understand.Ent, without_case=True):
    cc = func.metric(['Cyclomatic'])['Cyclomatic']
    if without_case :
        cfg = func.control_flow_graph()
        if cfg:
            for node in cfg.nodes():
                if node.kind().lower() in ['switch-case', 'switch-default']:
                    cc -= 1
    return cc

def open_db(dbFileName=None):
    global db
    try:
        db = understand.open(dbFileName)
    except understand.UnderstandError as e:
        print(f'[x] Error {e} opening udb')
        sys.exit(-1)

def calc_leopard():
    global functions_leopard
    for file in get_c_cpp_files():
        # print(f'[i] Start parsing [{file.longname()}]')
        for func in get_c_cpp_functions(file):
            leopard = LEOPARD()
            input_ref_lines = get_func_inputs_ref_lines(func)
            local_ref_lines = get_local_variables_ref_lines(func)
            merged_ref_lines = {**input_ref_lines, **local_ref_lines}
            leopard.file_name = file.longname()
            leopard.function_ent = func
            leopard.cm.c1 = calc_cc(func)
            leopard.cm.c2, leopard.cm.c3, leopard.cm.c4 = calc_c2_c3_c4(func)
            leopard.vm.v1 = len(func.parameters().split(','))
            leopard.vm.v2 = calc_v2(func, local_ref_lines)
            leopard.vm.v3, leopard.vm.v4, leopard.vm.v5 = calc_v3_v4_v5(func)
            leopard.vm.v6, leopard.vm.v7, leopard.vm.v8 = calc_v6_v7_v8(func)
            leopard.vm.v9, leopard.vm.v11 = calc_v9_v11(func, merged_ref_lines)
            leopard.vm.v10 = calc_v10(func)

            functions_leopard[leopard.cm.score].append(leopard)
    
    save_result()

def save_result():
    global functions_leopard
    
    with open('scitools_understand_leopard_results.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['CM', 'VM', 'Function_Name', 'File_Path','C1','C2','C3','C4', 'V1', 'V2', 'V3', 'V4', 'V5', 'V6', 'V7', 'V8', 'V9', 'V10', 'V11'])
        sorted_cm = sorted(functions_leopard.keys(), reverse=True)
        for cm_score in sorted_cm:
            sorted_vm = sorted(functions_leopard[cm_score], key=lambda x: x.vm.score, reverse=True)
            for item in sorted_vm:
                writer.writerow(
                    [
                        cm_score, 
                        item.vm.score, 
                        item.function_ent.name(), 
                        item.file_name,
                        item.cm.c1, item.cm.c2, item.cm.c3, item.cm.c4,
                        item.vm.v1, item.vm.v2, item.vm.v3, item.vm.v4, item.vm.v5,
                        item.vm.v6, item.vm.v7, item.vm.v8, item.vm.v9, item.vm.v10,
                        item.vm.v11
                    ]
                )
    print('[i] Done!')

def print_result():
    global functions_leopard
    sorted_keys = sorted(functions_leopard.keys(), reverse=True)
    for key in sorted_keys:
        sorted_values = sorted(functions_leopard[key], key=lambda x: x.vm.score, reverse=True)
        print('------------------------------------')
        print(f'Complexity : {key}')
        print('------------------------------------')
        for value in sorted_values:
            print(f'\t- Score: {value.vm.score}, Function: {value.function_ent.name()}, Path: {value.file_name}')

def main():
    global db
    print(f'[i] Plugin executed with the version {understand.version()}')
    dbFileName = './XXX.und'
    open_db(dbFileName)
    print(f'[i] Start processing [{db.name()}]')
    calc_leopard()
    db.close()

if __name__ == '__main__':
    main()