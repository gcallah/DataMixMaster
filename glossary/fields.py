from backendcore.data.form_filler import (
    DESCR, DISP_NAME
)
import backendcore.data.fields as cflds
from backendcore.data.fields import (
    FLD_TYPE,
    IS_KEY_FLD,
    MARKDOWN,
)

ACRONYM = 'acronym'
DEFINITION = 'definition'
SOURCE = 'source'
TERM = 'term'

TEST_FLD_NM = ACRONYM
TEST_FLD_DISP_NM = 'Acronym'

GLOSSARY_FIELDS = {
    ACRONYM: {
        DISP_NAME: TEST_FLD_DISP_NM,
        DESCR: 'The term\'s acronym',
    },
    TERM: {
        DISP_NAME: 'Term',
        DESCR: 'The term',
        IS_KEY_FLD: 1,
    },
    DEFINITION: {
        DISP_NAME: 'Definition',
        DESCR: 'The term\'s definition',
        FLD_TYPE: MARKDOWN,
    },
    SOURCE: {
        DISP_NAME: 'Source',
        DESCR: 'The source of the entry.',
    },
}


def get_flds() -> dict:
    return GLOSSARY_FIELDS


def get_fld_names() -> list:
    return cflds.get_fld_names(GLOSSARY_FIELDS)


def get_disp_name(fld_nm: str) -> dict:
    return cflds.get_disp_name(GLOSSARY_FIELDS, fld_nm)


def main():
    print(f'{get_flds()=}')


if __name__ == '__main__':
    main()
