"""
This module provides the API chooser form.
"""

import backendcore.data.form_filler as ff

from api_data.api_fields import (
    CAN_PROVINCE,
    CAT_CODE,
    COUNTRY,
    PROVINCE,
    STATE_CODE,
)

import api_data.cat_query as catqry
import api_data.factor_query as fqry

import geo_data.country_query as ctrqry
import geo_data.can_prov_query as cpqry
import geo_data.state_query as stqry

DSRC_FORM_FLDS = [
    {
        ff.FLD_NM: 'text',
        ff.QSTN: 'Search for text in data source',
        ff.OPT: True,
        ff.DEFAULT: '',
    },
    {
        ff.FLD_NM: 'factor1',
        ff.QSTN: 'Factor',
        ff.CHOICES: fqry.get_choices(),
        ff.OPT: True,
        ff.DEFAULT: ff.ALL,
        ff.MULTI: True,
        ff.SUBFIELDS: [
            {
                ff.FLD_NM: CAT_CODE,
                ff.QSTN: 'Category',
                ff.OPT: True,
                ff.CHOICES: catqry.get_choices_by_fact(),
                ff.DEFAULT: ff.ALL,
                ff.MULTI: True,
            },
        ],
    },
    {
        ff.FLD_NM: COUNTRY,
        ff.QSTN: 'Country',
        ff.OPT: True,
        ff.DEFAULT: ff.NONE,
        ff.MULTI: True,
        ff.CHOICES: ctrqry.get_choices(),
    },
    {
        ff.FLD_NM: STATE_CODE,
        ff.QSTN: 'U.S. State',
        ff.OPT: True,
        ff.DEFAULT: ff.NONE,
        ff.MULTI: True,
        ff.CHOICES: stqry.get_choices(),
    },
    {
        ff.FLD_NM: PROVINCE,
        ff.QSTN: CAN_PROVINCE,
        ff.OPT: True,
        ff.DEFAULT: ff.NONE,
        ff.MULTI: True,
        ff.CHOICES: cpqry.get_choices(),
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
