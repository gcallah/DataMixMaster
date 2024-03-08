"""
This module provides the glossary query form
"""

import backendcore.data.form_filler as ff

from bibliography.fields import (
    AUTHORS, TITLE, KEYWORDS,
)

BIBLIO_FORM_FLDS = [
    {
        ff.FLD_NM: AUTHORS,
        ff.QSTN: 'Authors:',
        ff.PARAM_TYPE: ff.QUERY_STR,
        ff.OPT: True,
    },
    {
        ff.FLD_NM: TITLE,
        ff.QSTN: 'Title:',
        ff.PARAM_TYPE: ff.QUERY_STR,
        ff.OPT: True,
    },
    {
        ff.FLD_NM: KEYWORDS,
        ff.QSTN: 'Keywords:',
        ff.PARAM_TYPE: ff.QUERY_STR,
        ff.OPT: True,
    }
]


def get_form() -> list:
    return BIBLIO_FORM_FLDS


def get_form_descr():
    """
    For Swagger!
    """
    return ff.get_form_descr(BIBLIO_FORM_FLDS)


def get_fld_names() -> list:
    return ff.get_fld_names(BIBLIO_FORM_FLDS)


def main():
    print(f'Form: {get_form()=}\n\n')
    print(f'Form: {get_form_descr()=}\n\n')
    print(f'Field names: {get_fld_names()=}\n\n')


if __name__ == "__main__":
    main()
