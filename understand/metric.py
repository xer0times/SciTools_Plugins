from typing import List, Dict, Optional, Union, Tuple, Any

class Metric:
    """
    Accessors for available metrics and metric descriptions.
    """

    @staticmethod
    def description(metricname: str) -> str:
        """
        Return a description of the metric.

        Parameters:
            metricname (str): the name of the metric

        Returns:
            str: the description of the metric or empty string if the metric name is not found.
        """
        pass

    @staticmethod
    def list(kindstring: Optional[str] = None) -> List[str]:
        """
        Return a list of metric names.

        Parameters:
            kindstring (str or None): optional, a language-specific entity filter string

        Returns:
            list[str]: metrics defined for entities matching the given kindstring or all possible metric names if no kindstring is given.
        """
        pass
