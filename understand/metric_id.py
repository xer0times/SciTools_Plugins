from typing import List, Dict, Optional, Union, Tuple, Any
from .cache import Cache
from .db import Db
from .ent import Ent
from .arch import Arch

class MetricId:
    """
    Metric plugin object.

    This object is provided to a metric plugin’s test_* and value functions. Use the id() to find the requested metric id.
    """

    @staticmethod
    def cache(self, id: Optional[str] = None) -> Optional[Cache]:
        """
        Return a cache that can be used to store, retrieve, and share data.

        If id is not given, it will be a script-specific identifier. This function may return None if caching is not available.

        Parameters:
            id (Optional[str]): Identifier for the cache. Defaults to None.

        Returns:
            Optional[Cache]: A cache object or None.
        """
        pass

    @staticmethod
    def db(self) -> Db:
        """
        Return the database associated with this metric.

        Returns:
            Db: The database.
        """
        pass

    @staticmethod
    def id(self) -> str:
        """
        Return the id of the requested metric.

        Returns:
            str: The id of the requested metric.
        """
        pass

    @staticmethod
    def list(self, 
             ent: Optional[Ent] = None, 
             arch: Optional[Arch] = None, 
             db: Optional[Db] = None, 
             entkindstr: Optional[str] = None) -> List[str]:
        """
        Return the list of built-in metrics.

        This only lists metrics calculated by Understand, and does not include any metrics provided by plugins. So, it is safe to call from a metric plugin. 
        This function should be used instead of the following four functions: ent.metrics, arch.metrics, db.metrics, or Metrics.list. 
        Those functions are not safe to call from a Metric plugin because they include metrics defined by metric plugins.

        Parameters:
            ent (Optional[Ent]): An entity to list metrics for. Defaults to None.
            arch (Optional[Arch]): An architecture to list metrics for. Defaults to None.
            db (Optional[Db]): A database to list metrics for. Defaults to None.
            entkindstr (Optional[str]): An entity kind string which may be empty. Defaults to None.

        Returns:
            List[str]: A list of metric names.
        """
        pass
