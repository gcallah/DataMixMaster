from backendcore.data.form_filler import (
    DESCR, DISP_NAME, DATE,
)
import backendcore.data.fields as cflds
from backendcore.data.fields import (
    FLD_TYPE,
    IS_KEY_FLD,
    MARKDOWN,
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
SN = 'sn'
LANGUAGE = 'language'
ABSTRACT = 'abstract'
DOI = 'doi'
REVIEW = 'review'
URL = 'url'

TEST_FLD_NM = MONGO_ID
TEST_FLD_DISP_NM = 'Our identifier for the publication'

BIBLIO_FIELDS = {
    MONGO_ID: {
        DISP_NAME: TEST_FLD_DISP_NM,
        DESCR: 'The term\'s acronym',
        IS_KEY_FLD: 1,
    },
    TITLE: {
        DISP_NAME: 'Title',
        DESCR: 'The publicaion\'s full title',
    },
    PUB_TYPE: {
        DISP_NAME: 'Publication Type',
        DESCR: 'The publication\'s type',
    },
    PUBLISHER: {
        DISP_NAME: 'Publisher',
        DESCR: 'The publication\'s publisher',
    },
    SUBJECT: {
        DISP_NAME: 'Subject',
        DESCR: 'The publication\'s subject',
    },
    JOURNAL: {
        DISP_NAME: 'Journal',
        DESCR: 'The publication\'s journal',
    },
    PUB_DATE: {
        DISP_NAME: 'Publication Date',
        DESCR: 'The date of publishing',
        FLD_TYPE: DATE,
    },
    VOLUME: {
        DISP_NAME: 'Volume',
        DESCR: 'The publication\'s volume',
    },
    ISSUE: {
        DISP_NAME: 'Issue',
        DESCR: 'The publication\'s Issue',
    },
    EDITION: {
        DISP_NAME: 'Edition',
        DESCR: 'The publication\'s edition',
    },
    MEDIUM: {
        DISP_NAME: 'Medium',
        DESCR: 'The publication\'s medium',
    },
    AUTHORS: {
        DISP_NAME: 'Authors',
        DESCR: 'The publication\'s authors',
    },
    EDITORS: {
        DISP_NAME: 'Editors',
        DESCR: 'The publication\'s editors',
    },
    TRANSLATORS: {
        DISP_NAME: 'Translators',
        DESCR: 'The publication\'s translators',
    },
    REVIEWEES: {
        DISP_NAME: 'Reviewees',
        DESCR: 'The publication\'s reviewees',
    },
    KEYWORDS: {
        DISP_NAME: 'Keywords',
        DESCR: 'The publication\'s keywords',
    },
    CITY: {
        DISP_NAME: 'City',
        DESCR: 'The city where the publication was published',
    },
    ISBN: {
        DISP_NAME: 'ISN',
        DESCR: 'The publication\'s International Standard Book Number',
    },
    SN: {
        DISP_NAME: 'SN',
        DESCR: 'The publication\'s SN',
    },
    LANGUAGE: {
        DISP_NAME: 'Language',
        DESCR: 'The publication\'s Language',
    },
    ABSTRACT: {
        DISP_NAME: 'Abstract',
        DESCR: 'The publication\'s abstract',
        FLD_TYPE: MARKDOWN,
    },
    DOI: {
        DISP_NAME: 'DOI',
        DESCR: 'The publication\'s Digital Object Identifier',
    },
    REVIEW: {
        DISP_NAME: 'Review',
        DESCR: 'The publication\'s review',
    },
    URL: {
        DISP_NAME: 'URL',
        DESCR: 'The publication\'s URL',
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
