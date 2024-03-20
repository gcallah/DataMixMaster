from backendcore.data.form_filler import (
    DESCR,
    DISP_NAME,
    DATE,
    URL,
    OPT,
)
import backendcore.data.fields as cflds
from backendcore.data.fields import (
    FLD_TYPE,
    IS_KEY_FLD,
    MARKDOWN,
    HIDDEN,
    WIDTH,
)
from common.constants import OBJ_ID_NM

MONGO_ID = OBJ_ID_NM
TITLE = 'title'
PUB_TYPE = 'pub_type'
PUBLISHER = 'publisher'
SUBJECT = 'subject'
JOURNAL = 'journal'
PUB_DATE = 'date'
VOLUME = 'volume'
ISSUE = 'issue'
EDITION = 'edition'
MEDIUM = 'medium'
AUTHORS = 'authors'
EDITORS = 'editors'
TRANSLATORS = 'translators'
REVIEWEES = 'reviewees'
KEYWORDS = 'keywords'
CITY = 'city'
ISBN = 'isbn'
LANGUAGE = 'language'
ABSTRACT = 'abstract'
DOI = 'doi'
BIBLIO_URL = 'url'

TEST_FLD_NM = MONGO_ID
TEST_FLD_DISP_NM = 'Our identifier for the publication'

BIBLIO_FIELDS = {
    MONGO_ID: {
        DISP_NAME: TEST_FLD_DISP_NM,
        IS_KEY_FLD: 1,
        HIDDEN: True,
    },
    TITLE: {
        DISP_NAME: 'Title',
        MARKDOWN: True,
    },
    PUB_TYPE: {
        DISP_NAME: 'Publication Type',
        OPT: True,
        HIDDEN: True,
    },
    PUBLISHER: {
        DISP_NAME: 'Publisher',
        OPT: True,
        HIDDEN: True,
    },
    SUBJECT: {
        DISP_NAME: 'Subject',
        OPT: True,
    },
    JOURNAL: {
        DISP_NAME: 'Journal',
        OPT: True,
    },
    PUB_DATE: {
        DISP_NAME: 'Publication Date',
        FLD_TYPE: DATE,
        OPT: True,
    },
    VOLUME: {
        DISP_NAME: 'Volume',
        OPT: True,
        HIDDEN: True,
    },
    ISSUE: {
        DISP_NAME: 'Issue',
        OPT: True,
        HIDDEN: True,
    },
    EDITION: {
        DISP_NAME: 'Edition',
        OPT: True,
        HIDDEN: True,
    },
    MEDIUM: {
        DISP_NAME: 'Medium',
        OPT: True,
        HIDDEN: True,
    },
    AUTHORS: {
        DISP_NAME: 'Authors',
        DESCR: "The publication's authors, in a comma seperated list without "
               "spaces",
        OPT: True,
    },
    EDITORS: {
        DISP_NAME: 'Editors',
        DESCR: "The publication's editors in a comma seperated list without "
               "spaces",
        OPT: True,
        HIDDEN: True,
    },
    TRANSLATORS: {
        DISP_NAME: "Translators",
        DESCR: "The publication's translators in a comma seperated list "
               "without spaces",
        OPT: True,
        HIDDEN: True,
    },
    REVIEWEES: {
        DISP_NAME: "Reviewees",
        DESCR: "The publication's reviewees in a comma seperated list without "
               "spaces",
        OPT: True,
        HIDDEN: True,
    },
    KEYWORDS: {
        DISP_NAME: "Keywords",
        DESCR: "The publication's keywords in a comma seperated list without "
               "spaces",
        OPT: True,
    },
    CITY: {
        DISP_NAME: 'City',
        OPT: True,
        HIDDEN: True,
    },
    ISBN: {
        DISP_NAME: 'IBSN',
        DESCR: "The publication's International Standard Book Number",
        OPT: True,
        HIDDEN: True,
    },
    LANGUAGE: {
        DISP_NAME: 'Language',
        OPT: True,
        HIDDEN: True,
    },
    ABSTRACT: {
        DISP_NAME: 'Abstract',
        MARKDOWN: True,
        OPT: True,
        WIDTH: 70,
    },
    DOI: {
        DISP_NAME: 'DOI',
        DESCR: 'The publication\'s Digital Object Identifier',
        OPT: True,
        HIDDEN: True,
    },
    BIBLIO_URL: {
        DISP_NAME: 'URL',
        FLD_TYPE: URL,
        OPT: True,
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
