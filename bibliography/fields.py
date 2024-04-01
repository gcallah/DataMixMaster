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
    URL,
)
from common.constants import OBJ_ID_NM

import sfa.securities.sec_type_query as sqry

ABSTRACT = 'abstract'
AUTHORS = 'authors'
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
LINK_DISP_NM = 'Link'

BIBLIO_FIELDS = {
    TITLE: {
        DISP_NAME: 'Title',
        MARKDOWN: True,
        WIDTH: 60,
    },
    AUTHORS: {
        DISP_NAME: 'Authors',
        DESCR: "The publication's authors",
    },
    SEC_TYPE: {
        DISP_NAME: 'Security type',
        DESCR: 'Which security type the entry relates to.',
        CHOICES: sqry.get_choices(),
    },
    JOURNAL: {
        DISP_NAME: 'Journal',
    },
    KEYWORDS: {
        DISP_NAME: "Keywords",
        DESCR: "The publication's keywords",
    },
    ABSTRACT: {
        DISP_NAME: 'Abstract',
        MARKDOWN: True,
        WIDTH: 70,
    },
    URL: {
        DISP_NAME: f'{LINK_DISP_NM}:',
        HIDDEN: True,
    },
    CITY: {
        DISP_NAME: 'City',
        HIDDEN: True,
    },
    DOI: {
        DISP_NAME: 'DOI',
        DESCR: 'The publication\'s Digital Object Identifier',
        HIDDEN: True,
    },
    EDITION: {
        DISP_NAME: 'Edition',
        HIDDEN: True,
    },
    EDITORS: {
        DISP_NAME: 'Editors',
        DESCR: "The publication's editors in a comma-separated list",
        HIDDEN: True,
    },
    ISBN: {
        DISP_NAME: 'IBSN',
        DESCR: "The publication's International Standard Book Number",
        HIDDEN: True,
    },
    ISSUE: {
        DISP_NAME: 'Issue',
        HIDDEN: True,
    },
    LANGUAGE: {
        DISP_NAME: 'Language',
        HIDDEN: True,
    },
    MEDIUM: {
        DISP_NAME: 'Medium',
        HIDDEN: True,
    },
    MONGO_ID: {
        DISP_NAME: TEST_FLD_DISP_NM,
        IS_KEY_FLD: 1,
        HIDDEN: True,
    },
    PUBLISHER: {
        DISP_NAME: 'Publisher',
        HIDDEN: True,
    },
    PUB_DATE: {
        DISP_NAME: 'Publication Date',
        FLD_TYPE: DATE,
    },
    PUB_TYPE: {
        DISP_NAME: 'Publication Type',
        HIDDEN: True,
    },
    SUBJECT: {
        DISP_NAME: 'Subject',
    },
    TRANSLATORS: {
        DISP_NAME: "Translators",
        DESCR: "The publication's translators in a comma-separated list",
        HIDDEN: True,
    },
    VOLUME: {
        DISP_NAME: 'Volume',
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
