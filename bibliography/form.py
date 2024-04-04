"""
This module provides the glossary query form
"""

import backendcore.data.form_filler as ff
from backendcore.data.form_filler import (
    FLD_NM,
    OPT,
    PARAM_TYPE,
    QSTN,
    FLD_LEN,
)

from bibliography.fields import (
    AUTHORS,
    ABSTRACT,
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
    TITLE,
    TRANSLATORS,
    URL,
    VOLUME,
)

from lib_common.shared_flds import (
    CREATE_SEC_FORM_FLD,
    INSTRUCTIONS_FLD,
    PASS_FORM_FLD,
    SEC_SRCH_FORM_FLD,
)

PUB_TYPE_DEFAULT = 'WWW'

PUB_TYPE_CHOICES = {
    'ARTI': 'Article',
    'BLOG': 'Blog post',
    'BOOK': 'Book',
    'REVW': 'Book review',
    'COMM': 'Comment',
    'PAPR': 'Paper',
    PUB_TYPE_DEFAULT: 'Website',
}

AUTHORS_PROMPT = 'Authors:'
KEYWORDS_PROMPT = 'Keywords:'
TITLE_PROMPT = 'Title:'


BIBLIO_FORM_FLDS = [
    INSTRUCTIONS_FLD,
    {
        FLD_NM: AUTHORS,
        QSTN: AUTHORS_PROMPT,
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
        FLD_NM: TITLE,
        QSTN: TITLE_PROMPT,
        PARAM_TYPE: ff.QUERY_STR,
        OPT: True,
    },
    SEC_SRCH_FORM_FLD,
]


BIBLIO_CREATE_FORM_FLDS = [
    {
        FLD_NM: TITLE,
        QSTN: TITLE_PROMPT,
        OPT: False,
        FLD_LEN: 70,
    },
    {
        FLD_NM: AUTHORS,
        QSTN: AUTHORS_PROMPT,
        OPT: False,
    },
    CREATE_SEC_FORM_FLD,
    {
        FLD_NM: URL,
        QSTN: 'URL:',
        OPT: True,
    },
    {
        FLD_NM: KEYWORDS,
        OPT: False,
        QSTN: KEYWORDS_PROMPT,
    },
    # the next one should be a choice field
    {
        FLD_NM: PUB_TYPE,
        QSTN: 'Publication type:',
        OPT: True,
        ff.CHOICES: PUB_TYPE_CHOICES,
        ff.DEFAULT: PUB_TYPE_DEFAULT,
    },
    {
        FLD_NM: PUBLISHER,
        QSTN: 'Publisher:',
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
        FLD_LEN: 200,
        OPT: True,
    },
    {
        FLD_NM: DOI,
        QSTN: 'Digital Object Identifier (DOI):',
        OPT: True,
    },
    PASS_FORM_FLD,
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
