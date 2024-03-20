"""
This module provides the glossary query form
"""

import backendcore.data.form_filler as ff

from backendcore.data.form_filler import FLD_NM  # for tests

from api_server.consts import (
    PASS_PHRASE
)

from glossary.fields import (
    ACRONYM,
    TERM,
    DEFINITION,
    SOURCE,
    MORE_INFO,
)

GLOSSARY_FORM_FLDS = [
    {
        FLD_NM: 'Instructions',
        ff.QSTN: 'Leave all fields blank to see all glossary entries.',
        ff.INSTRUCTIONS: True,
    },
    {
        FLD_NM: ACRONYM,
        ff.QSTN: 'Acronym:',
        ff.PARAM_TYPE: ff.QUERY_STR,
        ff.OPT: True,
    },
    {
        FLD_NM: TERM,
        ff.QSTN: 'Term:',
        ff.PARAM_TYPE: ff.QUERY_STR,
        ff.OPT: True,
    },
]

GLOSSARY_CREATE_FORM_FLDS = [
    {
        ff.FLD_NM: TERM,
        ff.QSTN: 'Enter the term being defined:',
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: ACRONYM,
        ff.QSTN: 'Enter the acronym of the term:',
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: DEFINITION,
        ff.QSTN: 'Enter the definition of the term:',
        ff.PARAM_TYPE: ff.QUERY_STR,
        ff.FLD_LEN: 80,
    },
    {
        ff.FLD_NM: SOURCE,
        ff.QSTN: 'Enter the source:',
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: MORE_INFO,
        ff.QSTN: 'A link to additional information about the term:',
        ff.PARAM_TYPE: ff.QUERY_STR,
        ff.OPT: True,
    },
    {
        ff.FLD_NM: PASS_PHRASE,
        ff.QSTN: 'Enter your pass phrase:',
        ff.INPUT_TYPE: ff.PASSWORD,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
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
