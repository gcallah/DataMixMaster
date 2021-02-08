# Copyright © 2021 API MixMaster LLC. All rights reserved.

from typing import List

from aql.obj.base import OrderedAQLDict, AQLList
from aql.obj.common import DSS
from source.data_set import DataSet
from source.join_cols import join_cols
from source.join_rows import join_rows

"""
File contains objects related to AQL query joins.
"""


class AQLJoin(OrderedAQLDict):
    """
    Holds join instructions.
    """
    def exec(self, **kwargs) -> DataSet:
        for k in self.order:
            kwargs[DSS] = self.dct[k].exec(**kwargs)
        ds = join_cols(kwargs[DSS])
        return ds


class AQLRowJoins(AQLList):
    """
    Holds list of row joins.
    """
    def exec(self, **kwargs) -> DataSet:
        print("Exec'ing row joins")
        for ent in self.lst:
            kwargs[DSS] = ent.exec(**kwargs)
        return kwargs[DSS]


class AQLRowJoin(AQLList):
    """
    Holds list of API IDs to join vertically.
    """
    def exec(self, **kwargs) -> List[DataSet]:
        dss = kwargs[DSS]
        lst = super().exec(**kwargs)
        print(f'Vertically joining dss from APIS in {lst}')
        return join_rows(dss, lst)