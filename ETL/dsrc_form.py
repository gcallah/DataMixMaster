"""
This module provides the API chooser form.
"""

import common.form_filler as ff
from ETL.dsrc_fields import (
    CAT_CODE,
    CAT_CODE2,
    COUNTRY,
    STATE_CODE,
)

import api_data.cat_query as catqry
import api_data.factor_query as fqry

import geo_data.country_query as ctrqry
import geo_data.state_query as stqry

DSRC_FORM_FLDS = [
    {
        ff.FLD_NM: 'text',
        ff.QSTN: 'Search for text in name or description',
        ff.OPT: True,
        ff.DEFAULT: '',
    },
    {
        ff.FLD_NM: 'factor1',
        ff.QSTN: 'Factor',
        ff.CHOICES: fqry.get_choices(),
        ff.SUBFIELDS: [
            {
                ff.FLD_NM: CAT_CODE,
                ff.QSTN: 'Primary category',
                ff.OPT: True,
                ff.DEFAULT: ff.ALL,
                ff.CHOICES: catqry.get_choices_by_fact(),
            },
        ],
    },
    {
        ff.FLD_NM: 'factor2',
        ff.QSTN: 'Factor',
        ff.CHOICES: fqry.get_choices(),
        ff.SUBFIELDS: [
            {
                ff.FLD_NM: CAT_CODE2,
                ff.QSTN: 'Secondary category',
                ff.OPT: True,
                ff.DEFAULT: ff.ALL,
                ff.CHOICES: catqry.get_choices_by_fact(),
            },
        ],
    },
    {
        ff.FLD_NM: COUNTRY,
        ff.QSTN: 'Country',
        ff.OPT: True,
        ff.DEFAULT: ff.ALL,
        ff.CHOICES: ctrqry.get_choices(),
    },
    {
        ff.FLD_NM: STATE_CODE,
        ff.QSTN: 'U.S. State',
        ff.OPT: True,
        ff.DEFAULT: ff.ALL,
        ff.CHOICES: stqry.get_choices(),
    },
]


def get_form() -> list:
    return DSRC_FORM_FLDS


def get_form_descr():
    """
    For Swagger, but here will be {} at present.
    That's becauwe the "query" is performed in browser
    memory.
    """
    return ff.get_form_descr(DSRC_FORM_FLDS)


def get_fld_names() -> list:
    return ff.get_fld_names(DSRC_FORM_FLDS)


def main():
    # print(f'Form: {get_form()=}')
    # Here, get_form_descr will be {}, since the frontend doesn't
    # run an API query based on this form, but queries in memory.
    # print(f'Form: {get_form_descr()=}')
    # print(f'Field names: {get_fld_names()=}')
    pass


if __name__ == "__main__":
    main()
