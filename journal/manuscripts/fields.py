from backendcore.data.form_filler import (
    DESCR, DISP_NAME
)
import backendcore.data.fields as cflds

NAME = cflds.NAME
CODE = cflds.CODE
FLD_TYPE = cflds.FLD_TYPE
MARKDOWN = cflds.MARKDOWN

TEST_FLD_NM = CODE
TEST_FLD_DISP_NM = 'Sample Code'
TITLE = 'title'
TITLE_DISP_NAME = 'Title'
WCOUNT = 'wcount'
WCOUNT_DISP_NAME = 'Word Count'
AUTHORS = 'authors'
AUTHORS_DISP_NAME = 'Authors'
TEXT = 'text'
TEXT_DISP_NAME = 'Text'
ABSTRACT = 'abstract'
ABSTRACT_DISP_NAME = 'Abstract'

FIELDS = {
    CODE: {
        DISP_NAME: TEST_FLD_DISP_NM,
        cflds.IS_KEY_FLD: 1,
    },
    TITLE: {
        DISP_NAME: TITLE_DISP_NAME,
        DESCR: 'Title of the manuscript.'
    },
    WCOUNT: {
        DISP_NAME: WCOUNT_DISP_NAME,
        DESCR: 'Approximate number of words in the manuscript',
        FLD_TYPE: 'INT',
    },
    AUTHORS: {
        DISP_NAME: AUTHORS_DISP_NAME,
        DESCR: 'List of authors of the manuscript',
    },
    TEXT: {
        DISP_NAME: TEXT_DISP_NAME,
        DESCR: 'Main text of the manuscript',
    },
    ABSTRACT: {
        DISP_NAME: ABSTRACT_DISP_NAME,
        DESCR: 'Short description of the manuscript and its goals and conclusions',
        MARKDOWN: 1,
    },
}


def get_flds() -> dict:
    return FIELDS


def get_fld_names() -> list:
    return cflds.get_fld_names(FIELDS)


def get_disp_name(fld_nm: str) -> dict:
    return cflds.get_disp_name(FIELDS, fld_nm)


def main():
    print(f'{get_flds()=}')


if __name__ == '__main__':
    main()
