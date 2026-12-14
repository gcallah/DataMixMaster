"""
This module contains AQL entities dealing with transforming data columns.
"""
import random

from common.constants import (
    NAME,
)

import datasource.col as col
import datasource.data_frame as dfr
import datasource.data_series as dsrs
import report.data_set as ds
import aql.aql_entities as aent

FUNC = aent.FUNC
sample_func = aent.sample_func

COL_TI = 'ColumnTransformInstruction'

DEF_COL_TYPE_TI_NM = "def_column_type_TI"

ORIGIN = aent.ORIGIN
DEF_ORIGIN = aent.DEF_ORIGIN

TYPE = 'type'
RENAME = 'rename'
FORMAT = 'format'
RESAMPLE = 'resample'
COL_TIS_ORDER = [NAME, TYPE, RESAMPLE, FORMAT, RENAME]

# AQL breaks up datasets into single columns, so we can say that:
DATA_COL = 0


class ColTI(aent.AQLField):
    """
    The parent class of all column transform instructions.
    """
    def __init__(self, name='ColTI', val=None):
        super().__init__(name, val)


class NameTI(ColTI):
    """
    Holds a column name, to be used for selecting a col.
    """
    def __init__(self, col_name):
        super().__init__(NAME, col_name)

    def exec(self, **kwargs):
        """
        Creates a new data_set containing only one column
        selected by name.
        """
        dset = aent._check_for_data_set(self.name, kwargs)
        dset = ds.new_ds(dset)
        dset.select_col(self.value)
        return dset


def sample_col_type():
    return random.choice(col.get_valid_types())


class TypeColTI(ColTI):
    """
    Holds a type for type-casting
    """
    def __init__(self, col_type):
        if not col.is_valid_type(col_type):
            raise ValueError(f'Bad column type in TypeColTI: {col_type=}')
        super().__init__(TYPE, col_type)

    def exec(self, **kwargs):
        """
        Type-casts a DataSet column.
        The DataSet here is guaranteed to be a single column!
        """
        dset = aent._check_for_data_set(self.name, kwargs)
        dset.retype_col(self.value)
        return dset


class ResampleColTI(aent.AQLDict):
    """
    Holds name of func that will resample a DataSet.
    The DataSet here is guaranteed to be a single column!
    """
    def exec(self, **kwargs):
        """
        Resamples a DataSet column.
        The DataSet here is guaranteed to be a single column!
        """
        resample_params = super().exec(**kwargs)
        kwargs.update(resample_params)
        dset = aent._check_for_data_set(self.name, kwargs)
        dset = ds.new_ds(dset)
        dset.adj_freq(
            new_freq=kwargs.get(aent.FREQ),
            func=kwargs.get(FUNC),
            origin=kwargs.get(aent.ORIGIN, aent.DEF_ORIGIN),
            label=kwargs.get(aent.LABEL),
            closed=kwargs.get(aent.CLOSED)
        )
        return dset


class FormatColTI(ColTI):
    """
    Holds name of string format to apply to a DataSet.
    """
    def exec(self, **kwargs):
        """
        Applies string format to a DataSet column.
        """
        dset = aent._check_for_data_set(self.name, kwargs)
        dset.format_col(dset.get_col_name(DATA_COL), self.value)
        return dset


class RenameColTI(ColTI):
    """
    Holds the name a DataSet's column should be transformed into.
    """
    def exec(self, **kwargs):
        """
        Rename a DataSet's column.
        """
        dset = aent._check_for_data_set(self.name, kwargs)
        dset.rename_col(dset.get_col_name(DATA_COL), self.value)
        return dset


class Close(aent.AQLField):
    """
    `close` must be the name of a valid closed parameter.
    """
    def __init__(self, name, close):
        """
        """
        if not dfr.is_valid_close(close):
            raise ValueError(f'Bad close passed to AQLClose: {close=}')
        super().__init__(name, close)


class AQLFunc(aent.AQLField):
    """
    Holds a key-value pair. "name" is the key.
    `func` must be the name of a function we know about.
    """
    def __init__(self, name, func):
        """
        This field should hold the name of a function.
        Right now, the only functions whose names we use like this
        are sampling functions, so we'll just check there.
        """
        if not dsrs.is_valid_sampling_func(func):
            raise ValueError(f'Bad func passed to AQLFunc: {func=}')
        super().__init__(name, func)


class ColSpec(aent.PipelineAQLDict):
    """
    Column transformation instructions for just one DataSet column.
    """
    def __init__(self, components, order=COL_TIS_ORDER):
        aent._validate_comps(COL_TI, components, COL_TIS_ORDER,
                             mandatory=NAME)
        super().__init__(COL_TI, components, order)

    def exec(self, **kwargs):
        """
        Copies DataSet, selects one column from it, and applies transformations
        to it.
        """
        dset = aent._check_for_data_set(self.name, kwargs)
        ret = kwargs.copy()
        ret[aent.DS] = dset.copy()
        for instruction in self.order:
            ret[aent.DS] = self.components[instruction].exec(**ret)
        return ret[aent.DS]


class ColSpecs(aent.AQLList):
    """
    Holds a list of column transformation instructions.
    """
    def __init__(self, components):
        super().__init__(aent.COLS, components)

    def exec(self, **kwargs):
        """
        Transforms columns one-by-one then joins them.
        """
        cols = super().exec(**kwargs)
        return ds.join_data_sets(cols)


def adj_col_freq(dset: ds.DataSet,
                 col_nm,
                 freq: str,
                 origin: str) -> ds.DataSet:
    """
    Resample one column.
    """
    ds_just_this_col = ds.new_ds(dset)
    ds_just_this_col.select_col(col_nm)
    ds_just_this_col.adj_freq(freq, origin=origin)
    return ds_just_this_col


def adj_col_freqs(dset: ds.DataSet,
                  freq: str,
                  origin: str) -> ds.DataSet:
    """
    Adjust the frequency for all columns.
    """
    return ds.join_data_sets([
        adj_col_freq(dset, col_nm, freq, origin)
        for col_nm in dset.get_col_names()
    ])


def _type_one(dset: ds.DataSet, col_nm: str) -> ds.DataSet:
    dset = ds.new_ds(dset)
    dset.select_col(col_nm)
    return DefaultTypeCol(
        name=DEF_COL_TYPE_TI_NM
    ).exec(**{aent.DS: dset})


def _type_all(dset: ds.DataSet) -> ds.DataSet:
    return ds.join_data_sets([
        _type_one(dset, col_nm)
        for col_nm in dset.get_col_names()
    ])


def _get_origin(**kwargs):
    if aent.DSS in kwargs and len(kwargs[aent.DSS]) > 0:
        return kwargs[aent.DSS][0].get_last_date()
    return kwargs.get(ORIGIN, DEF_ORIGIN)


class DefaultColSpecs(aent.AQLObject):
    """
    A default column specification for when one isn't given in the AQL.
    """
    def __init__(self):
        super().__init__('DefaultColSpecs')

    def exec(self, **kwargs):
        """
        Selects all the DataSet's columns.
        If the target frequency differs from the
        DataSet's frequency, then applies a default transformation.
        Why the copy()?
        """
        dset = aent._check_for_data_set(self.name, kwargs)
        freq = kwargs.get(aent.FREQ)
        if not freq:
            return dset
        dset = dset.copy()
        dset = _type_all(dset)
        return adj_col_freqs(
            dset, freq, origin=_get_origin(**kwargs)
        )


class DefaultTypeCol(aent.AQLObject):
    """
    Applies a default type-casting option.
    """
    def exec(self, **kwargs):
        """
        Type-casts a DataSet column.
        At this point, the DataSet is a single column entity.
        Thus we can just check col 0!
        """
        dset = aent._check_for_data_set(self.name, kwargs)
        dset = ds.new_ds(dset)
        dset.retype_col(aent.DEF_TYPE)
        if not dset.is_col_all_null(0):
            return dset
        # typecast failed; return original DataSet:
        return kwargs[aent.DS]


def parse_rename(new_name: str) -> RenameColTI:
    """
    A rename transformation instruction can be any string.
    It will rename a column with that name.
    """
    return RenameColTI(RENAME, new_name)


def parse_format(fmt: str) -> FormatColTI:
    """
    Creates an AQL object to format a column.
    `fmt` must be a valid Python string formatter.
    These instructions are always applied to single-col
    DataSets, so no need to specify the column.
    """
    return FormatColTI(FORMAT, fmt)


def parse_type(col_type: str) -> TypeColTI:
    """
    A type TI should be a valid column type (see col.py).
    """
    return TypeColTI(col_type)


def parse_name(name: str) -> NameTI:
    return NameTI(name)


def parse_label(label: str) -> aent.AQLField:
    return aent.AQLField(LABEL, label)


def parse_closed(closed: str) -> aent.AQLField:
    return Close(CLOSED, closed)


def parse_func(func: str) -> AQLFunc:
    return AQLFunc(aent.FUNC, func)


FUNC = aent.FUNC
CLOSED = aent.CLOSED
LABEL = aent.LABEL
RESAMPLE_PARAM = {
    FUNC: parse_func,
    CLOSED: parse_closed,
    LABEL: parse_label,
}
VALID_RESAMPLE_FUNC = FUNC  # for testing!


def is_valid_resample(nm):
    return nm in RESAMPLE_PARAM


def parse_resample_ti(nm, param):
    """
    The args are the name of the resample parameter and its value.
    """
    if not is_valid_resample(nm):
        raise ValueError(f"Unknown resample TI {nm=}")
    return RESAMPLE_PARAM[nm](param)


def parse_resamples(resamples: dict):
    """
    A resample spec is one or more of
        RESAMPLE_PARAM_NAME: RESAMPLE PARAM
    """
    if not resamples:
        raise ValueError("Resample has no instructions.")
    resample_tis = dict()
    for nm, param in resamples.items():
        resample_tis[nm] = parse_resample_ti(nm, param)
    return ResampleColTI(RESAMPLE, resample_tis)


COL_PARSERS = {
    NAME: parse_name,
    TYPE: parse_type,
    RESAMPLE: parse_resamples,
    FORMAT: parse_format,
    RENAME: parse_rename
}


def parse_col_TIs(subcomps: dict) -> ColSpec:
    """
    Col Transformation Instructions are a dictionary of col instructions. So:
        COL_PARSERS_NAME: COL_PARSERS_ARG
    """
    col_tis = aent.parse_aql_level("Column transforms", subcomps,
                                   COL_PARSERS)
    return ColSpec(col_tis)


def parse_col_specs(col_specs: dict) -> ColSpecs:
    """
    The column specs are a list of columns and their respective TIs.
    """
    parsed_specs = []
    for col_tis in col_specs:
        parsed_specs.append(parse_col_TIs(col_tis))
    return ColSpecs(parsed_specs)
