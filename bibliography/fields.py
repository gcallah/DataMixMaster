import backendcore.data.fields as cflds
from backendcore.data.fields import (
    FLD_TYPE,
    HIDDEN,
    IS_KEY_FLD,
    MARKDOWN,
    WIDTH,
)
from backendcore.data.form_filler import (
    CHOICES,
    DESCR,
    DISP_NAME,
    DATE,
    OPT,
    URL,
)
from common.constants import OBJ_ID_NM

import sfa.securities.sec_type_query as sqry

ABSTRACT = 'abstract'
AUTHORS = 'authors'
BIBLIO_URL = 'url'
CITY = 'city'
DOI = 'doi'
EDITION = 'edition'
EDITORS = 'editors'
ISBN = 'isbn'
ISSUE = 'issue'
JOURNAL = 'journal'
KEYWORDS = 'keywords'
LANGUAGE = 'language'
MEDIUM = 'medium'
MONGO_ID = OBJ_ID_NM
PUBLISHER = 'publisher'
PUB_DATE = 'date'
PUB_TYPE = 'pub_type'
REVIEWEES = 'reviewees'
SUBJECT = 'subject'
SEC_TYPE = 'sec_type'
TITLE = 'title'
TRANSLATORS = 'translators'
VOLUME = 'volume'

TEST_FLD_NM = MONGO_ID
TEST_FLD_DISP_NM = 'Our identifier for the publication'

BIBLIO_FIELDS = {
    ABSTRACT: {
        DISP_NAME: 'Abstract',
        MARKDOWN: True,
        OPT: True,
        WIDTH: 70,
    },
    AUTHORS: {
        DISP_NAME: 'Authors',
        DESCR: "The publication's authors in a comma-separated list",
    },
    BIBLIO_URL: {
        DISP_NAME: 'URL',
        FLD_TYPE: URL,
        OPT: True,
    },
    CITY: {
        DISP_NAME: 'City',
        OPT: True,
        HIDDEN: True,
    },
    DOI: {
        DISP_NAME: 'DOI',
        DESCR: 'The publication\'s Digital Object Identifier',
        OPT: True,
        HIDDEN: True,
    },
    EDITION: {
        DISP_NAME: 'Edition',
        OPT: True,
        HIDDEN: True,
    },
    EDITORS: {
        DISP_NAME: 'Editors',
        DESCR: "The publication's editors in a comma-separated list",
        OPT: True,
        HIDDEN: True,
    },
    ISBN: {
        DISP_NAME: 'IBSN',
        DESCR: "The publication's International Standard Book Number",
        OPT: True,
        HIDDEN: True,
    },
    ISSUE: {
        DISP_NAME: 'Issue',
        OPT: True,
        HIDDEN: True,
    },
    JOURNAL: {
        DISP_NAME: 'Journal',
        OPT: True,
    },
    KEYWORDS: {
        DISP_NAME: "Keywords",
        DESCR: "The publication's keywords in a comma-separated list",
    },
    LANGUAGE: {
        DISP_NAME: 'Language',
        OPT: True,
        HIDDEN: True,
    },
    MEDIUM: {
        DISP_NAME: 'Medium',
        OPT: True,
        HIDDEN: True,
    },
    MONGO_ID: {
        DISP_NAME: TEST_FLD_DISP_NM,
        IS_KEY_FLD: 1,
        HIDDEN: True,
    },
    PUBLISHER: {
        DISP_NAME: 'Publisher',
        OPT: True,
        HIDDEN: True,
    },
    PUB_DATE: {
        DISP_NAME: 'Publication Date',
        FLD_TYPE: DATE,
        OPT: True,
    },
    PUB_TYPE: {
        DISP_NAME: 'Publication Type',
        OPT: True,
        HIDDEN: True,
    },
    SEC_TYPE: {
        DISP_NAME: 'Security type',
        DESCR: 'Which security type the entry relates to.',
        CHOICES: sqry.get_choices(),
        OPT: True,
    },
    SUBJECT: {
        DISP_NAME: 'Subject',
        OPT: True,
    },
    TITLE: {
        DISP_NAME: 'Title',
        MARKDOWN: True,
    },
    TRANSLATORS: {
        DISP_NAME: "Translators",
        DESCR: "The publication's translators in a comma-separated list",
        OPT: True,
        HIDDEN: True,
    },
    VOLUME: {
        DISP_NAME: 'Volume',
        OPT: True,
        HIDDEN: True,
    },
}


def get_flds() -> dict:
    return BIBLIO_FIELDS


def get_fld_names() -> list:
    return cflds.get_fld_names(BIBLIO_FIELDS)


def get_disp_name(fld_nm: str) -> dict:
    return cflds.get_disp_name(BIBLIO_FIELDS, fld_nm)


def main():
    print(f'{get_flds()=}')


if __name__ == '__main__':
    main()
