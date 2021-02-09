# Copyright © 2021 API MixMaster LLC. All rights reserved.

from aql.obj.base import AQLObject, AQLDict
from source.data_set import DataSet
from source.post_process import retitle
from source.transform import filter_start, post_filter

"""
File contains objects related to actions taken on a DataSet after it's been 
joined.
"""


class AQLTitle(AQLObject):
    """
    Holds final name of DataSet.
    """
    def exec(self, ds: DataSet):
        """
        Gives the DataSet a new title.
        """
        print(f"Changing result DataSet name from {ds.name} to {self.name}")
        return retitle(ds, self.name)


class AQLStart(AQLObject):
    """
    Holds the DataSet's desired start datetime.
    """
    def exec(self, ds: DataSet):
        """
        Filters out rows before the start datetime.
        """
        print(f"Filtering for start datetime of {self.name}")
        return filter_start(ds, self.name)


class AQLFilter(AQLObject):
    """
    Holds the DataSet's filter kind.
    """
    def exec(self, ds: DataSet):
        """
        Filter's the DataSet's according to the filter kind.
        """
        print(f"Filtering out rows using filter kind = {self.name}")
        return post_filter(ds, self.name)


class AQLPostJoin(AQLDict):
    """
    Holds instructions for post-join DataSet modifications.
    """
    def exec(self, ds):
        """
        Modifies a DataSet after it's been joined.
        """
        print(f"Perform post join operations.")
        for k in self.dct:
            ds = self.dct[k].exec(ds)
        return ds