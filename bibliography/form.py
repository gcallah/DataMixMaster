"""
This module provides the glossary query form
"""

from api_server.consts import (
    PASS_PHRASE
)

import backendcore.data.form_filler as ff
from backendcore.data.form_filler import (
    FLD_NM,
    OPT,
    PARAM_TYPE,
    QSTN
)

from bibliography.fields import (
    AUTHORS,
    ABSTRACT,
    BIBLIO_URL,
    CITY,
    DOI,
    EDITION,
    EDITORS,
    ISBN,
    ISSUE,
    JOURNAL,
    KEYWORDS,
    LANGUAGE,
    MEDIUM,
    PUBLISHER,
    PUB_DATE,
    PUB_TYPE,
    REVIEWEES,
    SEC_TYPE,
    SUBJECT,
    TITLE,
    TRANSLATORS,
    VOLUME,
)

import sfa.securities.sec_type_query as sqry

AUTHORS_PROMPT = 'Authors:'
KEYWORDS_PROMPT = 'Keywords:'
SEC_TYPE_PROMPT = 'Security type:'
TITLE_PROMPT = 'Title:'


BIBLIO_FORM_FLDS = [
    {
        FLD_NM: AUTHORS,
        QSTN: AUTHORS_PROMPT,
        PARAM_TYPE: ff.QUERY_STR,
        OPT: True,
    },
    {
        FLD_NM: TITLE,
        QSTN: TITLE_PROMPT,
        PARAM_TYPE: ff.QUERY_STR,
        OPT: True,
    },
    {
        FLD_NM: KEYWORDS,
        QSTN: KEYWORDS_PROMPT,
        PARAM_TYPE: ff.QUERY_STR,
        OPT: True,
    },
    {
        FLD_NM: SEC_TYPE,
        QSTN: SEC_TYPE_PROMPT,
        PARAM_TYPE: ff.QUERY_STR,
        ff.CHOICES: sqry.get_choices(),
        OPT: True,
    },
]


BIBLIO_CREATE_FORM_FLDS = [
    {
        FLD_NM: TITLE,
        QSTN: TITLE_PROMPT,
        OPT: False,
    },
    {
        FLD_NM: AUTHORS,
        QSTN: AUTHORS_PROMPT,
        OPT: False,
    },
    {
        FLD_NM: SEC_TYPE,
        QSTN: SEC_TYPE_PROMPT,
        ff.CHOICES: sqry.get_choices(),
        ff.DEFAULT: sqry.get_default(),
        OPT: False,
    },
    {
        FLD_NM: BIBLIO_URL,
        QSTN: 'URL:',
        OPT: True,
    },
    {
        FLD_NM: KEYWORDS,
        QSTN: KEYWORDS_PROMPT,
    },
    # the next one should be a choice field
    {
        FLD_NM: PUB_TYPE,
        QSTN: 'Publication type:',
        OPT: True,
    },
    {
        FLD_NM: PUBLISHER,
        QSTN: 'Publisher:',
        OPT: True,
    },
    {
        FLD_NM: SUBJECT,
        QSTN: 'Subject:',
        OPT: True,
    },
    {
        FLD_NM: JOURNAL,
        QSTN: 'Journal:',
        OPT: True,
    },
    {
        FLD_NM: PUB_DATE,
        QSTN: 'Publication date:',
        OPT: True,
    },
    {
        FLD_NM: VOLUME,
        QSTN: 'Volume:',
        OPT: True,
    },
    {
        FLD_NM: ISSUE,
        QSTN: 'Issue:',
        OPT: True,
    },
    {
        FLD_NM: EDITION,
        QSTN: 'Edition:',
        OPT: True,
    },
    {
        FLD_NM: MEDIUM,
        QSTN: 'Medium:',
        OPT: True,
    },
    {
        FLD_NM: EDITORS,
        QSTN: 'Editors:',
        OPT: True,
    },
    {
        FLD_NM: TRANSLATORS,
        QSTN: 'Translators:',
        OPT: True,
    },
    {
        FLD_NM: REVIEWEES,
        QSTN: 'Reviewees:',
        OPT: True,
    },
    {
        FLD_NM: CITY,
        QSTN: 'City:',
        OPT: True,
    },
    {
        FLD_NM: ISBN,
        QSTN: 'ISBN:',
        OPT: True,
    },
    {
        FLD_NM: LANGUAGE,
        QSTN: 'Language:',
        OPT: True,
    },
    {
        FLD_NM: ABSTRACT,
        QSTN: 'Abstract:',
        OPT: True,
    },
    {
        FLD_NM: DOI,
        QSTN: 'Digital Object Identifier (DOI):',
        OPT: True,
    },
    {
        FLD_NM: PASS_PHRASE,
        QSTN: 'Enter your pass phrase:',
        ff.INPUT_TYPE: ff.PASSWORD,
    },
]


def get_form() -> list:
    return BIBLIO_FORM_FLDS


def get_create_form() -> list:
    return BIBLIO_CREATE_FORM_FLDS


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
