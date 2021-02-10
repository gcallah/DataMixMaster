# Copyright © 2021 API MixMaster LLC. All rights reserved.

"""
File contains objects related to AQL queries.
"""

from aql.obj.base import AQLObject, AQLDict, OrderedAQLDict, AQLList
from aql.obj.common import DS
from exceptions.exceptions import BadQueryError
from source.data_set import DataSet
from source.join_cols import join_cols
from source.transform import (
    select_col, type_ds, resample, format_ds,
    rename_col, shift_index, select_rows
)


class AQLSourceID(AQLObject):
    """
    Holds the ID of the API to call.
    """
    def exec(self, **kwargs) -> DataSet:
        """
        Calls API and returns DataSet.
        """
        print(f"Exec'ing {self.__class__.__name__}. "
              f"Returning the DataSet for API={self.name}")
        ds = DataSet.from_api_call(self.name)
        return ds


class AQLIndexSpec(AQLDict):
    """
    Holds Index Spec. Details transformations to be done on a DataSet.
    """
    def exec(self, **kwargs) -> DataSet:
        ret = kwargs.copy()
        for k in self.dct:
            ret[DS] = self.dct[k].exec(**ret)
        return ret[DS]


class AQLIndexShift(AQLObject):
    """
    Holds index shift value.
    """
    def exec(self, **kwargs):
        """
        Shifts a DataSet's index.
        """
        # from aql.parse import ID
        # ds = shift_index(self.name, ds)
        print(f"Shift DataSet index.")
        ds = kwargs[DS]
        ds = shift_index(ds, self.name)
        return ds


class AQLRowSpec(AQLList):
    """
    A list of criteria to filter out a DataSet's rows.
    """
    def exec(self, **kwargs):
        # from aql.parse import ID
        # ds = kwargs[ID]
        # ds = shift_index(self.name, ds)
        print(f"Filter rows.")
        kwargs = kwargs.copy()
        for row_cond in self.lst:
            kwargs[DS] = row_cond.exec(**kwargs)
        return kwargs[DS]


class AQLRowCond(AQLObject):
    """
    Holds row filter condition.
    """
    def exec(self, **kwargs):
        """
        Filters rows by condition.
        """
        print(f"Filter rows by condition: {self.name}")
        return select_rows(kwargs[DS], self.name)


class AQLColSpecs(AQLList):
    """
    Holds a list of Column Transformation Instructions.
    """
    def exec(self, **kwargs):
        """
        Transforms columns one-by-one then joins them.
        """
        print("Transform each column separately.")
        cols = super().exec(**kwargs)
        print("Join transformed columns.")
        return join_cols(cols)


class AQLColSpec(OrderedAQLDict):
    """
    Column Transformation Instructions for just one DataSet column.
    """
    def __init__(self, name, dct, order):
        from aql.parse import NAME
        if NAME not in dct:
            raise BadQueryError(f"Col Spec missing required field: {NAME}.")
        super().__init__(name, dct, order)

    def exec(self, **kwargs):
        """
        Copies DataSet, selects one column from it, and applies transformations
        to it.
        """
        ret = kwargs.copy()
        ret[DS] = ret[DS].copy()
        for k in self.order:
            ret[DS] = self.dct[k].exec(**ret)
        return ret[DS]


class NameColTI(AQLObject):
    """
    Holds a column name.
    """
    def exec(self, **kwargs):
        """
        Picks a column out by name.
        """
        print(f"Select column named {self.name}")
        return select_col(kwargs[DS], self.name)


class TypeColTI(AQLObject):
    """
    Holds a type for type-casting
    """
    def exec(self, **kwargs):
        """
        Type-casts a DataSet column.
        """
        print(f"Type-cast to {self.name}")
        return type_ds(kwargs[DS], self.name)


class ResampleColTI(AQLDict):
    """
    Holds name of func that will resample a DataSet.
    """
    def exec(self, **kwargs):
        """
        Resamples a DataSet column.
        """
        from aql.parse import FREQ, FUNC, ORIGIN, CLOSED, LABEL
        kwargs.copy()
        resample_params = super().exec(**kwargs)
        kwargs.update(resample_params)
        ds = kwargs[DS]
        print(f"Apply resample {self.dct} to DataSet (name={ds.name}).")
        print(f"{kwargs.get(FREQ)=}")
        print(f"{kwargs.get(FUNC)=}")
        print(f"{kwargs.get(ORIGIN)=}")
        return resample(
            ds=ds,
            freq=kwargs.get(FREQ),
            func=kwargs.get(FUNC),
            origin=kwargs.get(ORIGIN),
            label=kwargs.get(LABEL),
            closed=kwargs.get(CLOSED)
        )


class FormatColTI(AQLObject):
    """
    Holds name of string format to apply to a DataSet.
    """
    def exec(self, **kwargs):
        """
        Applies string format to a DataSet column.
        """
        print(f"Apply format {self.name} to DataSet")
        return format_ds(kwargs[DS], self.name)


class RenameColTI(AQLObject):
    """
    Holds the name a DataSet's column should be transformed into.
    """
    def exec(self, **kwargs):
        """
        Rename a DataSet's column.
        """
        ds = kwargs[DS]
        print(f"Rename DataSet col {ds.cols[0].name} to {self.name}")
        return rename_col(kwargs[DS], ds.cols[0].name, self.name)


class AQLQuery(OrderedAQLDict):
    """
    Holds query to fetch and transform a DataSet from a single source.
    """
    def exec(self, **kwargs) -> DataSet:
        ret = kwargs.copy()
        for k in self.order:
            ret[DS] = self.dct[k].exec(**ret)
        return ret[DS]