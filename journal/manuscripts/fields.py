from backendcore.data.form_filler import (
    DESCR, DISP_NAME
)
import backendcore.data.fields as cflds

NAME = cflds.NAME
CODE = cflds.CODE

TITLE = 'title'
WCOUNT = 'wcount'
TEST_FLD_NM = CODE
TEST_FLD_DISP_NM = 'Sample Code'


FIELDS = {
    CODE: {
        DISP_NAME: TEST_FLD_DISP_NM,
        cflds.IS_KEY_FLD: 1,
    },
    TITLE: {
        DISP_NAME: 'Title',
        DESCR: 'The title of the manuscript.'
    },
    WCOUNT: {
        DISP_NAME: 'Word Count',
        DESCR: 'Approximate number of words in the submission'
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
