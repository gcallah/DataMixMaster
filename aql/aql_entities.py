#!/usr/bin/env python3

# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
File contains classes AQL program.
"""
from typing import List
import random

import common.log as lg
import datasource.col as col
import datasource.data_frame as dfr
import datasource.data_series as dsrs
import datasource.freq as frq
import datasource.sort_order as sord
import datasource.time_fmts as tfmt
import report.data_set as ds
import report.rpt_params as rparams
import aql.new_ds_from_old as newds


ASC = sord.ASC
DESC = sord.DESC

DEF_ORIENT = dfr.DEF_DF_JSON_ORIENT

DS = 'DataSet'
DSS = 'DataSets'
TEST_DS1_NM = ds.TEST_DS1_NM
TEST_COL_NM = ds.TEST_COL_NM
TEST_DATA_SET = ds.TEST_DS1
DataSet = ds.DataSet
DEF_ORIGIN = 'start_day'
TAB_STOP = 4
DEF_COL_SPECS_NM = "def_column_specs"
DEF_COL_TYPE_TI_NM = "def_column_type_TI"
DEF_TYPE = col.FLOAT64

JOIN = 'join'
ROW_JOINS = 'row-joins'
JOIN_ORDER = [ROW_JOINS]

FREQ = 'freq'
ORIGIN = 'origin'
FUNC = 'func'
CLOSED = 'closed'
LABEL = 'label'
NAME = 'name'

MISSING_DATA = rparams.MISSING_DATA
STRIP_NAN = 'strip_nan'
TEST_MD = STRIP_NAN

sample_valid_close = dfr.sample_valid_close
sample_func = dsrs.sample_func
VALID_FREQ = frq.DAILY


class AQLObject:
    """
    A simple AQLObject with only a name.
    """
    def __init__(self, name):
        if name is None:
            name = self.__class__.__name__
        if not isinstance(name, str):
            raise TypeError(f'Bad type for AQLObject init: {type(name)=}')
        self.name = name

    def __str__(self):
        return self.name

    def __eq__(self, other):
        return self.name == other.name

    def _indent_print(self, indent):
        spaces = " "*indent
        lg.log_info(spaces + str(self))

    def pretty_print(self, indent=0):
        self._indent_print(indent)

    def exec(self, **kwargs):
        return self.name


class AQLDict(AQLObject):
    """
    A dict AQLObject.
    Each value executes independently of the rest.
    """
    def __init__(self, name, components):
        super().__init__(name)
        if not isinstance(components, dict):
            raise TypeError(f'Bad type in AQLDict init: {type(components)=}')
        self.components = components

    def __eq__(self, other):
        ret = super().__eq__(other)
        ret = ret and set(self.components) == set(other.components)
        for k in self.components:
            ret = ret and self.components[k] == other.components[k]
        return ret

    def exec(self, **kwargs) -> dict:
        lg.log_debug(f"Execing {self.name}")
        ret = dict()
        for key in self.components:
            ret[key] = self.components[key].exec(**kwargs)
        return ret

    def pretty_print(self, indent=0):
        self._indent_print(indent)
        indent += TAB_STOP
        for comp in self.components.values():
            comp.pretty_print(indent)


class PipelineAQLDict(AQLDict):
    """
    A dict AQLObject. Each value in the dict executes in a specific order. The
    return of each execution is used in the input for the next executable in
    the dict.
    """
    def __init__(self, name, components, order):
        super().__init__(name, components)
        if not isinstance(order, list):
            raise TypeError('Bad type for PipelineAQLDict order: '
                            + f'{type(order)=}')
        if len(components) > len(order):
            raise ValueError(f'In PipelineAQLDict, {len(components)=} must be '
                             + f'<= {len(order)=}.')
        self.order = [k for k in order if k in components]

    def exec(self, **kwargs):
        lg.log_debug(f"Exec'ing {self.name} in this order: {self.order}")
        ret = kwargs.copy()
        for key in self.order:
            ret[key] = self.components[key].exec(**ret)
        return ret


class AQLField(AQLObject):
    """
    Holds a key-value pair. "name" is the key.
    """
    def __init__(self, name, value):
        super().__init__(name)
        self.value = value

    def exec(self, **kwargs):
        lg.log_debug(f"Execing {self.name}")
        return self.value

    def is_callable(self):
        """
        Determine if this field holds the name of a function.
        Right now, the only functions whose names we use like this
        are sampling functions, so we'll just check there.
        """
        return dsrs.is_valid_sampling_func(self.value)

    def pretty_print(self, indent=0):
        self._indent_print(indent)
        lg.log_info(" "*(indent+TAB_STOP) + str(self.value))


class AQLFunc(AQLField):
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


class Close(AQLField):
    """
    `close` must be the name of a valid closed parameter.
    """
    def __init__(self, name, close):
        """
        """
        if not dfr.is_valid_close(close):
            raise ValueError(f'Bad close passed to AQLClose: {close=}')
        super().__init__(name, close)


def _validate_comps(name, comps, valid_comps, mandatory=None):
    """
    We may want to add type checking in here.
    """
    if mandatory is not None:
        if mandatory not in comps:
            raise ValueError(f'{name=} components must include {mandatory=}.')
    for comp in comps:
        if comp not in valid_comps:
            raise ValueError(f'Invalid component: {comp=} for {name=}')


class AQLList(AQLObject):
    """
    A List of AQL Objects.
    """
    def __init__(self, name: str, components: List[AQLObject]):
        super().__init__(name)
        if not isinstance(components, list):
            raise TypeError('Bad components type in AQLList: '
                            + f'{type(components)=}')
        for comp in components:
            if not isinstance(comp, AQLObject):
                raise TypeError(f'Bad type in AQLList: {type(comp)=}')
        self.components = components

    def exec(self, **kwargs) -> list:
        """
        Executes each element of the list independently of the others. Returns
        list of results.
        """
        lg.log_debug(f"Execing {self.name}")
        ret = []
        for comp in self.components:
            ret.append(comp.exec(**kwargs))
        return ret

    def pretty_print(self, indent=0):
        self._indent_print(indent)
        indent += TAB_STOP
        for comp in self.components:
            comp.pretty_print(indent)

    def __len__(self):
        return len(self.components)


CONSTS = 'consts'
BEFORE_QUERIES = 'before-queries'
QUERIES = 'queries'
POST_JOIN = 'post-join'
PROG_EXEC_ORDER = [CONSTS, BEFORE_QUERIES, QUERIES, JOIN, POST_JOIN]


class AQLProg(PipelineAQLDict):
    """
    Root of program tree.
    """
    def __init__(self, name, components, order=PROG_EXEC_ORDER):
        """
        We insert a default JOIN if the user does not supply one.
        """
        if JOIN not in components:
            components[JOIN] = ProgJoin(JOIN, dict(), JOIN_ORDER)
        super().__init__(name, components, order)

    def exec(self) -> ds.DataSet:
        result = dict()
        for k in self.order:
            ret = self.components[k].exec(**result)
            result.update(ret)
        return result.get(DS)


class AQLQueries(AQLList):
    """
    List of AQL queries.
    """
    def exec(self, **kwargs):
        """
        Sequentially executes each element of the list. The return from the
        execution of a prior element may be used in the execution of the
        next.
        """
        lg.log_debug(f"Execing {self.name}")
        kwargs[DSS] = []
        for comp in self.components:
            kwargs[DSS].append(comp.exec(**kwargs))
        return kwargs


QUERY = 'query'
COLS = 'cols'
ROWS = 'rows'
INDEX = 'index'
ID = 'id'
ROW_COND = 'row_cond'
QUERY_SPEC_ORDER = [ID, INDEX, ROWS, COLS]


class AQLQuery(PipelineAQLDict):
    """
    Holds query to fetch and transform a DataSet from a single source.
    """
    def __init__(self, name, components, order=QUERY_SPEC_ORDER):
        _validate_comps(name, components, QUERY_SPEC_ORDER, mandatory=ID)
        super().__init__(name, components, order)
        if COLS not in self.components:
            self.components[COLS] = DefaultColSpecs(DEF_COL_SPECS_NM)
            self.order.append(COLS)

    def exec(self, **kwargs) -> ds.DataSet:
        ret = kwargs.copy()
        for k in self.order:
            ret[DS] = self.components[k].exec(**ret)
        return ret[DS]


class SourceID(AQLField):
    """
    Holds the ID of the API to call.
    """
    def exec(self, **kwargs) -> ds.DataSet:
        """
        Calls API and returns DataSet.
        """
        lg.log_debug(f"Exec'ing SourceID: for api_id={self.value}.")
        dset = ds.dset_from_raw_data(self.value)
        if not dset:
            # If we could not construct a DataSet from an API call,
            # we immediately stop exec'ing our AQL program.
            # TODO: we should add the data source's name to this message.
            raise NotImplementedError(
                "A data source you called is currently unavailable. "
                "Our team has been notified and is looking into this."
            )
        return dset


class IndexShift(AQLField):
    """
    Holds index shift value.
    """
    def __init__(self, name, shift):
        if not frq.is_valid_date_shift(shift):
            raise ValueError(f'Bad date shift: {shift=}')
        super().__init__(name, shift)

    def exec(self, **kwargs):
        """
        Shifts a DataSet's index.
        """
        dset = kwargs[DS]
        dset.shift_dates(self.value)
        return dset


SHIFT = 'shift'
VALID_INDEX_COMPS = [IndexShift]


def _check_for_data_set(name, kwargs):
    if DS not in kwargs:
        raise ValueError(f'{name}.exec() must be passed a DataSet.')
    if not isinstance(kwargs[DS], ds.DataSet):
        raise TypeError(f'Bad type for DS arg to {name}: '
                        + f'{type(kwargs[DS])=}')


class IndexSpec(AQLDict):
    """
    Holds Index Spec. Details transformations to be done on a DataSet.
    exec() returns a DataSet.
    """
    def __init__(self, name, components):
        for comp in components.values():
            if type(comp) not in VALID_INDEX_COMPS:
                raise TypeError(f'Bad IndexSpec {comp=}')
        super().__init__(name, components)

    def exec(self, **kwargs) -> ds.DataSet:
        _check_for_data_set(self.name, kwargs)
        ret = kwargs.copy()
        for k in self.components:
            ret[DS] = self.components[k].exec(**ret)
        return ret[DS]


class RowCond(AQLField):
    """
    Holds row filter condition.
    """
    def __init__(self, name, value):
        """
        `value` must be a valid Python expression.
        We should also make sure it is boolean... but that awaits
        another day!
        """
        try:
            compile(value, '<string>', 'eval')
        except Exception:
            raise ValueError(f'Bad expression in RowCond: {value=}')
        super().__init__(name, value)

    def exec(self, **kwargs):
        """
        Filters rows by condition.
        """
        lg.log_debug(f"Filter rows by condition: {self.value}")
        _check_for_data_set(self.name, kwargs)
        return newds.select_rows(kwargs[DS], self.value)


class RowSpec(AQLList):
    """
    A list of criteria to filter out a DataSet's rows.
    """
    def __init__(self, name, row_conds):
        for cond in row_conds:
            if not isinstance(cond, RowCond):
                raise TypeError(f'Bad type in RowSpec: {type(cond)=}')
        super().__init__(name, row_conds)

    def exec(self, **kwargs):
        kwargs = kwargs.copy()
        for row_cond in self.components:
            kwargs[DS] = row_cond.exec(**kwargs)
        return kwargs[DS]


def _resample_one(dset: ds.DataSet,
                  col_nm,
                  freq: str,
                  origin: str) -> ds.DataSet:
    """
    Resample one column.
    """
    return newds.resample(
        newds.select_col(dset.copy(), col_nm),
        period=freq,
        origin=origin,
    )


def _resample_all(dset: ds.DataSet,
                  freq: str,
                  origin: str) -> ds.DataSet:
    """
    Resample all columns.
    """
    return ds.join_cols([
        _resample_one(dset, col_nm, freq, origin)
        for col_nm in dset.get_col_names()
    ])


def _type_one(dset: ds.DataSet, col_nm: str) -> ds.DataSet:
    return DefaultTypeCol(
        name=DEF_COL_TYPE_TI_NM
    ).exec(**{DS: newds.select_col(dset, col_nm)})


def _type_all(dset: ds.DataSet) -> ds.DataSet:
    return ds.join_cols([
        _type_one(dset, col_nm)
        for col_nm in dset.get_col_names()
    ])


def _get_origin(**kwargs):
    if DSS in kwargs and len(kwargs[DSS]) > 0:
        return kwargs[DSS][0].get_last_date()
    return kwargs.get(ORIGIN, DEF_ORIGIN)


class DefaultColSpecs(AQLObject):
    """
    A default column specification for when one isn't given in the AQL.
    """
    def exec(self, **kwargs):
        """
        Selects all the DataSet's columns.
        If the target frequency differs from the
        DataSet's frequency, then applies a default transformation.
        """
        lg.log_debug("Exec'ing default column specs")
        _check_for_data_set(self.name, kwargs)
        dset = kwargs[DS].copy()
        if not (freq := kwargs.get(FREQ)):
            return dset
        dset = _type_all(dset)
        return _resample_all(
            dset, freq, origin=_get_origin(**kwargs)
        )


class DefaultTypeCol(AQLObject):
    """
    Applies a default type-casting option.
    """
    def exec(self, **kwargs):
        """
        Type-casts a DataSet column.
        At this point, the DataSet is a single column entity.
        Thus we can just check col 0!
        """
        _check_for_data_set(self.name, kwargs)
        dset = newds.retype_cols(kwargs[DS], DEF_TYPE)
        if not dset.is_col_all_null(0):
            return dset
        # typecast failed; return original DataSet:
        return kwargs[DS]


class ColSpecs(AQLList):
    """
    Holds a list of column transformation instructions.
    """
    def exec(self, **kwargs):
        """
        Transforms columns one-by-one then joins them.
        """
        cols = super().exec(**kwargs)
        return ds.join_cols(cols)


class ColTI(AQLField):
    """
    The parent class of all column transform instructions.
    No contents for the moment.
    """
    pass


class NameTI(ColTI):
    """
    Holds a column name.
    """
    def exec(self, **kwargs):
        """
        Picks a column out by name.
        """
        print('Execing in NameTI')
        _check_for_data_set(self.name, kwargs)
        return newds.select_col(kwargs[DS], self.value)


def sample_col_type():
    return random.choice(col.get_valid_types())


class TypeColTI(ColTI):
    """
    Holds a type for type-casting
    """
    def __init__(self, name, col_type):
        if not col.is_valid_type(col_type):
            raise ValueError(f'Bad column type in TypeColTI: {col_type=}')
        super().__init__(name, col_type)

    def exec(self, **kwargs):
        """
        Type-casts a DataSet column.
        """
        print('Execing in TypeColTI')
        _check_for_data_set(self.name, kwargs)
        return newds.retype_cols(kwargs[DS], self.value)


class ResampleColTI(AQLDict):
    """
    Holds name of func that will resample a DataSet.
    """
    def exec(self, **kwargs):
        """
        Resamples a DataSet column.
        """
        kwargs.copy()
        resample_params = super().exec(**kwargs)
        kwargs.update(resample_params)
        return newds.resample(
            kwargs[DS],
            period=kwargs.get(FREQ),
            func=kwargs.get(FUNC),
            origin=kwargs.get(ORIGIN, DEF_ORIGIN),
            label=kwargs.get(LABEL),
            closed=kwargs.get(CLOSED)
        )


class FormatColTI(ColTI):
    """
    Holds name of string format to apply to a DataSet.
    """
    def exec(self, **kwargs):
        """
        Applies string format to a DataSet column.
        """
        return newds.format_cols(kwargs[DS], self.value)


class RenameColTI(ColTI):
    """
    Holds the name a DataSet's column should be transformed into.
    """
    def exec(self, **kwargs):
        """
        Rename a DataSet's column.
        """
        dset = kwargs[DS]
        return newds.rename_col(dset, dset.get_col_name(0), self.value)


TYPE = 'type'
RENAME = 'rename'
FORMAT = 'format'
RESAMPLE = 'resample'
COL_TIS_ORDER = [NAME, TYPE, RESAMPLE, FORMAT, RENAME]


class ColSpec(PipelineAQLDict):
    """
    Column transformation instructions for just one DataSet column.
    """
    def __init__(self, name, components, order=COL_TIS_ORDER):
        _validate_comps(name, components, COL_TIS_ORDER, mandatory=NAME)
        super().__init__(name, components, order)

    def exec(self, **kwargs):
        """
        Copies DataSet, selects one column from it, and applies transformations
        to it.
        """
        _check_for_data_set(self.name, kwargs)
        ret = kwargs.copy()
        ret[DS] = ret[DS].copy()
        for k in self.order:
            ret[DS] = self.components[k].exec(**ret)
        return ret[DS]


class ProgJoin(PipelineAQLDict):
    """
    Holds program-level join instructions.
    """
    def __init__(self, name, components, order=JOIN_ORDER):
        super().__init__(name, components, order)

    def exec(self, **kwargs):
        print("Exec'ing ProgJoin")
        for join in self.order:
            kwargs[DSS] = self.components[join].exec(**kwargs)
        if DSS in kwargs:
            kwargs[DS] = ds.join_cols(kwargs[DSS])
        else:
            kwargs[DS] = ds.EMPTY_DATA_SET
        return kwargs


class RowJoin(AQLList):
    """
    Holds list of tags of DataSets to join vertically.
    """
    def exec(self, **kwargs) -> List[ds.DataSet]:
        if DSS not in kwargs:
            raise ValueError(f'{DSS=} is missing from RowJoin args.')
        tags = super().exec(**kwargs)
        return ds.join_rows(kwargs[DSS], tags)


class RowJoins(AQLList):
    """
    Holds list of row joins.
    """
    def exec(self, **kwargs) -> ds.DataSet:
        for comp in self.components:
            kwargs[DSS] = comp.exec(**kwargs)
        return kwargs[DSS]


class PostJoin(AQLDict):
    """
    Holds instructions for post-join DataSet modifications.
    """
    def exec(self, **kwargs):
        """
        Modifies a DataSet after it's been joined.
        """
        _check_for_data_set(self.name, kwargs)
        for k in self.components:
            kwargs[DS] = self.components[k].exec(**kwargs)
        return kwargs


class Title(AQLField):
    """
    Holds final name of DataSet.
    """
    def exec(self, **kwargs):
        """
        Gives the DataSet a new title.
        """
        lg.log_debug(f"Execing {self.name}")
        _check_for_data_set(self.name, kwargs)
        return kwargs[DS].set_title(self.value)


class Orient(AQLField):
    """
    Reorients a DataSet
    """
    def __init__(self, name, orient):
        if not dfr.is_valid_orient(orient):
            raise ValueError(f'Invalid dframe orientation: {orient=}')
        super().__init__(name, orient)

    def exec(self, **kwargs):
        """
        Gives the DataSet a new title.
        """
        lg.log_debug(f"Execing {self.name}")
        _check_for_data_set(self.name, kwargs)
        kwargs[DS].orient(self.value)
        return kwargs[DS]


class Sort(AQLField):
    """
    Sorts a DataSet
    """
    def __init__(self, name, order):
        if not sord.is_valid_order(order):
            raise ValueError(f'Invalid sort order: {order=}')
        super().__init__(name, order)

    def exec(self, **kwargs):
        """
        Returns a sorted DataSet.
        """
        lg.log_debug(f"Execing {self.name}")
        _check_for_data_set(self.name, kwargs)
        return newds.sort(kwargs[DS], self.value)


class Start(AQLField):
    """
    Holds the DataSet's desired start datetime.
    """
    def __init__(self, name, date):
        if not tfmt.is_valid_date(date):
            raise ValueError(f'Invalid {date=} in Start constructor.')
        super().__init__(name, date)

    def exec(self, **kwargs):
        """
        Filters out rows before the start datetime.
        """
        lg.log_debug(f"Execing {self.name}")
        _check_for_data_set(self.name, kwargs)
        return kwargs[DS].filter_start(self.value)


class Origin(AQLField):
    """
    Holds the DataSet's desired... date orientation? The idea is that we might
    one day be able to use 'Monday' or 'Friday' as an origin value.
    """
    def __init__(self, name, date):
        if not tfmt.is_valid_date(date):
            raise ValueError(f'Invalid {date=} in Origin constructor.')
        super().__init__(name, date)


class Freq(AQLField):
    """
    Holds the DataSet's desired date frequency.
    """
    def __init__(self, name, freq):
        if not frq.is_valid_freq(freq):
            raise ValueError(f'Invalid {freq=} in Freq constructor.')
        super().__init__(name, freq)


VALID_MD_HANDLERS = [STRIP_NAN]


def is_valid_md_handler(md_handler):
    return md_handler in VALID_MD_HANDLERS


class MissingData(AQLField):
    """
    How do we handle missing data?
    """
    def __init__(self, md_handler):
        if not is_valid_md_handler(md_handler):
            raise ValueError(f'Bad param in MissingData: {md_handler=}')
        super().__init__(MISSING_DATA, md_handler)

    def exec(self, **kwargs):
        """
        Handles missing data with the method passed in the constructor.
        """
        lg.log_debug(f"Execing {self.name} with {self.value}")
        _check_for_data_set(self.name, kwargs)
        dset = kwargs[DS]
        if self.value == STRIP_NAN:
            dset.strip_nan()
        return dset


def main():
    """
    Executing this module can't involve importing a yaml file
    and the parse module!
    If we want to exectute it, it must be standalone.
    """
    print('No main at present.')


if __name__ == "__main__":
    main()
