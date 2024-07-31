"""
This module provides a sample query form.
"""

import backendcore.data.form_filler as ff

from sfa.risk_span.servicer_perf.fields import (
    AGENCY,
    SERVICER,
    get_choices,
)

FORM_FLDS = [
    {
        ff.FLD_NM: AGENCY,
        ff.QSTN: 'Agency:',
        ff.PARAM_TYPE: ff.QUERY_STR,
        ff.CHOICES: get_choices(AGENCY),
        ff.MULTI: True,  # user can pick more than one field!
        ff.PARAM_TYPE: ff.QUERY_STR,
        ff.DEFAULT: ff.ALL,
    },
    {
        ff.FLD_NM: SERVICER,
        ff.QSTN: 'Servicer:',
        ff.PARAM_TYPE: ff.QUERY_STR,
        ff.CHOICES: get_choices(SERVICER),
        ff.MULTI: True,  # user can pick more than one field!
        ff.PARAM_TYPE: ff.QUERY_STR,
        ff.DEFAULT: ff.ALL,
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


def main():
    print(f'Form: {get_form()=}')
    print(f'Form: {get_form_descr()=}')
    print(f'Field names: {get_fld_names()=}')


if __name__ == "__main__":
    main()
