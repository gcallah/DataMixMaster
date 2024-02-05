"""
This module provides the HMDA state query form.
"""

import backendcore.data.form_filler as ff

import geo_data.division_query as dqry
from geo_data.state_fields import DIVISION


STATE_FORM_FLDS = [
    {
        ff.FLD_NM: DIVISION,
        ff.QSTN: 'US Division:',
        ff.CHOICES: dqry.get_choices(),
        ff.PARAM_TYPE: ff.QUERY_STR,
        ff.DEFAULT: ff.ALL,
        ff.OPT: True,
    },
]


def get_form() -> list:
    return STATE_FORM_FLDS


def get_form_descr():
    """
    For Swagger!
    """
    return ff.get_form_descr(STATE_FORM_FLDS)


def get_fld_names() -> list:
    return ff.get_fld_names(STATE_FORM_FLDS)


def main():
    print(f'Form: {get_form()=}\n\n')
    print(f'Form: {get_form_descr()=}\n\n')
    print(f'Field names: {get_fld_names()=}\n\n')


if __name__ == "__main__":
    main()
