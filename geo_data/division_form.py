"""
This module provides the HMDA state query form.
"""

import backendcore.data.form_filler as ff

from geo_data.division_fields import REGION

import geo_data.region_query as rqry

DIVISION_FORM_FLDS = [
    {
        ff.FLD_NM: REGION,
        ff.QSTN: 'US Region:',
        ff.CHOICES: rqry.get_choices(),
        ff.PARAM_TYPE: ff.QUERY_STR,
        ff.DEFAULT: ff.ALL,
        ff.OPT: True,
    },
]


def get_form() -> list:
    return DIVISION_FORM_FLDS


def get_form_descr():
    """
    For Swagger!
    """
    return ff.get_form_descr(DIVISION_FORM_FLDS)


def get_fld_names() -> list:
    return ff.get_fld_names(DIVISION_FORM_FLDS)


def main():
    print(f'Form: {get_form()=}')
    print(f'Form: {get_form_descr()=}')
    print(f'Field names: {get_fld_names()=}')


if __name__ == "__main__":
    main()
