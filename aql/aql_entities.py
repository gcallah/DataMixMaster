#!/usr/bin/env python3

# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
File contains classes AQL program.
"""
from typing import List

import datasource.col as col
import datasource.data_frame as dfr
import datasource.data_series as dsrs
import datasource.freq as frq
import report.data_set as ds
import report.rpt_params as rparams


DS = 'DataSet'
DSS = 'DataSets'
TEST_DS1_NM = ds.TEST_DS1_NM
TEST_COL_NM = ds.TEST_COL_NM
TEST_DATA_SET = ds.TEST_DS1
DataSet = ds.DataSet
DEF_ORIGIN = 'start_day'
TAB_STOP = 4
DEF_COL_SPECS_NM = "def_column_specs"
DEF_TYPE = col.FLOAT64

FREQ = 'freq'
ORIGIN = 'origin'
FUNC = 'func'
CLOSED = 'closed'
LABEL = 'label'
NAME = 'name'

NEWLINE = '\n'
TAB = '\t'

MISSING_DATA = rparams.MISSING_DATA

sample_valid_close = dfr.sample_valid_close
sample_func = dsrs.sample_func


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

    def exec(self, **kwargs):
        return self.name

    def get_name(self) -> str:
        return self.name

    def contains(self, comp_nm: str) -> bool:
        """
        This is not a mistaken version of __contains__:
        it is for tree searching.
        The objects of the base class never contain anything.
        """
        return False


class AQLField(AQLObject):
    """
    Holds a key-value pair. "name" is the key.
    """
    def __init__(self, name, value):
        super().__init__(name)
        self.value = value

    def __str__(self):
        return f'{self.name}: {str(self.value)}'

    def exec(self, **kwargs):
        return self.value

    def is_callable(self):
        """
        Determine if this field holds the name of a function.
        Right now, the only functions whose names we use like this
        are sampling functions, so we'll just check there.
        """
        return dsrs.is_valid_sampling_func(self.value)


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

    def __str__(self):
        ret = f'{self.name}:{NEWLINE}'
        for comp in self.components:
            ret += f'{TAB}{str(self.components[comp])}{NEWLINE}'
        return ret

    def __eq__(self, other):
        ret = super().__eq__(other)
        ret = ret and set(self.components) == set(other.components)
        for k in self.components:
            ret = ret and self.components[k] == other.components[k]
        return ret

    def __contains__(self, key):
        return key in self.components

    def __getitem__(self, key):
        return self.components[key]

    def __setitem__(self, key, val):
        self.components[key] = val

    def contains(self, comp_nm: str) -> bool:
        """
        This is like a recursive version of __contains__.
        """
        if comp_nm in self.components:
            return True
        else:
            for comp in self.components.values():
                if comp.contains(comp_nm):
                    return True
        return False

    def exec(self, **kwargs) -> dict:
        ret = dict()
        for key in self.components:
            ret[key] = self.components[key].exec(**kwargs)
        return ret

    def add_comp(self, comp_nm, comp_val):
        """
        Descendants of this class can valid the comp pieces if they need/want
        to.
        """
        self.components[comp_nm] = comp_val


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
        self.order = [comp for comp in order if comp in components]

    def exec(self, **kwargs):
        ret = kwargs.copy()
        for key in self.order:
            ret[key] = self.components[key].exec(**ret)
        return ret


def _validate_comps(name, comps, valid_comps, mandatory=None):
    """
    We may want to add type checking in here.
    """
    if mandatory is not None:
        if mandatory not in comps:
            raise ValueError(f'{name=} {comps=} must include {mandatory=}.')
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

    def __str__(self):
        ret = f'{self.name}:{NEWLINE}'
        for comp in self.components:
            ret += f'{TAB}{str(comp)}{NEWLINE}'
        return ret

    def __len__(self):
        return len(self.components)

    def contains(self, comp_nm: str) -> bool:
        """
        This is like a recursive version of __contains__.
        """
        for comp in self.components:
            if comp.get_name() == comp_nm:
                return True
            if comp.contains(comp_nm):
                return True
        return False

    def exec(self, **kwargs) -> list:
        """
        Executes each element of the list independently of the others. Returns
        list of results.
        """
        ret = []
        for comp in self.components:
            ret.append(comp.exec(**kwargs))
        return ret

    def add_comp(self, comp_nm, comp_val):
        """
        Descendants of this class can valid the comp pieces if they need/want
        to.
        We don't need the name here!
        """
        self.components.append(comp_val)


COLS = 'cols'
ROWS = 'rows'
INDEX = 'index'
ROW_COND = 'row_cond'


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
    return kwargs[DS]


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
        dset = _check_for_data_set(self.name, kwargs)
        dset.select_rows(self.value)
        return dset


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


"""
A common parsing routine:
"""


def parse_aql_level(level_nm: str, subcomps: dict, parse_funcs: dict) -> dict:
    """
    Given we are at level X of our tokenized YAML, this parses level
    X + 1.
    It returns a dictionary containing the parsed components.
    """
    aql_objs = dict()
    for key in subcomps:
        # print(f'in parse_aql_level, {key=}')
        if key not in parse_funcs:
            raise ValueError(f"Invalid component in {level_nm}: {key}")
        aql_objs[key] = parse_funcs[key](subcomps[key])
    return aql_objs


def main():
    """
    Executing this module can't involve importing a yaml file
    and the parse module!
    If we want to exectute it, it must be standalone.
    """
    print('No main at present.')


if __name__ == "__main__":
    main()
