"""
This module provides the glossary query form
"""

import backendcore.data.form_filler as ff

from backendcore.data.form_filler import FLD_NM

from glossary.fields import (
    ACRONYM,
    DEFINITION,
    MORE_INFO,
    SOURCE,
    TERM,
)

from lib_common.shared_flds import (
    CREATE_SEC_FORM_FLD,
    PASS_FORM_FLD,
    SEC_SRCH_FORM_FLD,
)

TERM_PROMPT = 'Term:'
ACRO_PROMPT = 'Acronym:'

GLOSSARY_FORM_FLDS = [
    {
        FLD_NM: 'Instructions',
        ff.QSTN: 'Leave all fields blank to see all glossary entries.',
        ff.INSTRUCTIONS: True,
    },
    {
        FLD_NM: ACRONYM,
        ff.QSTN: ACRO_PROMPT,
        ff.PARAM_TYPE: ff.QUERY_STR,
        ff.OPT: True,
    },
    {
        FLD_NM: TERM,
        ff.QSTN: TERM_PROMPT,
        ff.PARAM_TYPE: ff.QUERY_STR,
        ff.OPT: True,
    },
    SEC_SRCH_FORM_FLD,
]

GLOSSARY_CREATE_FORM_FLDS = [
    {
        ff.FLD_NM: TERM,
        ff.QSTN: TERM_PROMPT,
        ff.OPT: False,
    },
    {
        ff.FLD_NM: ACRONYM,
        ff.QSTN: ACRO_PROMPT,
        ff.OPT: True,
    },
    {
        ff.FLD_NM: DEFINITION,
        ff.QSTN: 'Definition:',
        ff.FLD_LEN: 80,
    },
    CREATE_SEC_FORM_FLD,
    {
        ff.FLD_NM: SOURCE,
        ff.QSTN: 'Source:',
    },
    {
        ff.FLD_NM: MORE_INFO,
        ff.QSTN: 'A link to more information:',
        ff.OPT: True,
    },
    PASS_FORM_FLD,
]


def get_form() -> list:
    return GLOSSARY_FORM_FLDS


def get_create_form() -> list:
    return GLOSSARY_CREATE_FORM_FLDS


def get_form_descr() -> dict:
    """
    For Swagger!
    """
    return ff.get_form_descr(GLOSSARY_FORM_FLDS)


def get_fld_names() -> list:
    return ff.get_fld_names(GLOSSARY_FORM_FLDS)


def main():
    # print(f'Form: {get_form()=}\n\n')
    print(f'Form: {get_form_descr()=}\n\n')
    # print(f'Field names: {get_fld_names()=}\n\n')


if __name__ == "__main__":
    main()
