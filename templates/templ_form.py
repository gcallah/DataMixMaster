"""
This module provides a sample query form.
"""

import backendcore.data.form_filler as ff

from templates.templ_fields import SAMPLE_CODE

SAMPLE_FORM_FLDS = [
    {
        ff.FLD_NM: SAMPLE_CODE,
        ff.QSTN: 'Sample:',
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
]


def get_form() -> list:
    return SAMPLE_FORM_FLDS


def get_form_descr():
    """
    For Swagger!
    """
    return ff.get_form_descr(SAMPLE_FORM_FLDS)


def get_fld_names() -> list:
    return ff.get_fld_names(SAMPLE_FORM_FLDS)


def main():
    print(f'Form: {get_form()=}')
    print(f'Form: {get_form_descr()=}')
    print(f'Field names: {get_fld_names()=}')


if __name__ == "__main__":
    main()
