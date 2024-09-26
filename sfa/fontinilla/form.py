"""
This module provides a sample query form.
"""

import backendcore.data.form_filler as ff

from lib_common.shared_flds import INSTRUCTIONS_FLD

from sfa.fontinilla.fields import (
    INDEX,
    NUMERIC_FIELDS,
)

INDEX_LIST = [
    'CRTx AGG',
    'CRTx LMEZZ',
    'CRTx LMEZZ 2014',
    'CRTx LMEZZ 2015',
    'CRTx LMEZZ 2016',
    'CRTx LMEZZ 2017',
    'CRTx LMEZZ 2018',
    'CRTx LMEZZ 2019',
    'CRTx LMEZZ 2020',
    'CRTx LMEZZ 2021',
    'CRTx LMEZZ 2022',
    'CRTx LMEZZ 2023',
    'CRTx LMEZZ 2024',
    'CRTx LMEZZ/SUB',
    'CRTx SUB',
    'CRTx SUB 2015',
    'CRTx SUB 2016',
    'CRTx SUB 2017',
    'CRTx SUB 2018',
    'CRTx SUB 2019',
    'CRTx SUB 2020',
    'CRTx SUB 2021',
    'CRTx SUB 2022',
    'CRTx SUB 2023',
    'CRTx SUB 2024',
    'CRTx UMEZZ',
    'CRTx UMEZZ 2021',
    'CRTx UMEZZ 2022',
    'CRTx UMEZZ 2023',
    'CRTx UMEZZ 2024',
    'CRTx UMEZZ/LMEZZ',
]

INDICES = {}
for index in INDEX_LIST:
    INDICES[index] = index


FORM_FLDS = [
    INSTRUCTIONS_FLD,
    {
        ff.FLD_NM: INDEX,
        ff.QSTN: 'Index:',
        ff.PARAM_TYPE: ff.QUERY_STR,
        ff.CHOICES: INDICES,
        ff.MULTI: True,
        ff.DEFAULT: ff.ALL,
        ff.OPT: True,
    },
]

TIME_SERIES_FORM_FLDS = [
    {
        ff.FLD_NM: INDEX,
        ff.CHOICES: INDEX_LIST,
    },
    {
        ff.FLD_NM: 'Field',
        ff.CHOICES: NUMERIC_FIELDS,
    },
]


def get_form() -> list:
    return FORM_FLDS


def get_form_descr():
    """
    For Swagger!
    """
    return ff.get_form_descr(FORM_FLDS)


def get_fld_names() -> list:
    return ff.get_fld_names(FORM_FLDS)


def get_time_series_form() -> list:
    return TIME_SERIES_FORM_FLDS


def main():
    print(f'Form: {get_form()=}')
    print(f'Form: {get_form_descr()=}')
    print(f'Time series form: {get_time_series_form()=}')
    print(f'Field names: {get_fld_names()=}')
    return 0


if __name__ == "__main__":
    main()
