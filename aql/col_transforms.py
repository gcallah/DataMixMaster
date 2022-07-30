"""
This module contains AQL entities dealing with transforming data columns.
"""
import random

import datasource.col as col
import report.data_set as ds
import aql.aql_entities as aent
import aql.new_ds_from_old as newds

FUNC = aent.FUNC

COL_TI = 'col trans inst'

TYPE = 'type'
RENAME = 'rename'
FORMAT = 'format'
RESAMPLE = 'resample'
COL_TIS_ORDER = [aent.NAME, TYPE, RESAMPLE, FORMAT, RENAME]


class ColTI(aent.AQLField):
    """
    The parent class of all column transform instructions.
    """
    def __init__(self, name='ColTI', val=None):
        super().__init__(name, val)


class NameTI(ColTI):
    """
    Holds a column name.
    """
    def __init__(self, col_name):
        super().__init__(aent.NAME, col_name)

    def exec(self, **kwargs):
        """
        Picks a column out by name.
        """
        print('Execing in NameTI')
        aent._check_for_data_set(self.name, kwargs)
        return newds.select_col(kwargs[aent.DS], self.value)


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
        """
        dset = aent._check_for_data_set(self.name, kwargs)
        dset.retype_cols(self.value)
        return dset


class ResampleColTI(aent.AQLDict):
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
            kwargs[aent.DS],
            period=kwargs.get(aent.FREQ),
            func=kwargs.get(FUNC),
            origin=kwargs.get(aent.ORIGIN, aent.DEF_ORIGIN),
            label=kwargs.get(aent.LABEL),
            closed=kwargs.get(aent.CLOSED)
        )


class FormatColTI(ColTI):
    """
    Holds name of string format to apply to a DataSet.
    """
    def exec(self, **kwargs):
        """
        Applies string format to a DataSet column.
        """
        return newds.format_cols(kwargs[aent.DS], self.value)


class RenameColTI(ColTI):
    """
    Holds the name a DataSet's column should be transformed into.
    """
    def exec(self, **kwargs):
        """
        Rename a DataSet's column.
        """
        dset = kwargs[aent.DS]
        return newds.rename_col(dset, dset.get_col_name(0), self.value)


class ColSpec(aent.PipelineAQLDict):
    """
    Column transformation instructions for just one DataSet column.
    """
    def __init__(self, components, order=COL_TIS_ORDER):
        aent._validate_comps(COL_TI, components, COL_TIS_ORDER,
                             mandatory=aent.NAME)
        super().__init__(COL_TI, components, order)

    def exec(self, **kwargs):
        """
        Copies DataSet, selects one column from it, and applies transformations
        to it.
        """
        aent._check_for_data_set(self.name, kwargs)
        ret = kwargs.copy()
        ret[aent.DS] = ret[aent.DS].copy()
        for k in self.order:
            ret[aent.DS] = self.components[k].exec(**ret)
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
        return ds.join_cols(cols)
