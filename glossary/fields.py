from backendcore.data.form_filler import (
    DESCR,
    DISP_NAME
)

import backendcore.data.fields as cflds
from backendcore.data.fields import (
    IS_KEY_FLD,
    MARKDOWN,
    MORE_INFO,
    MORE_INFO_DISP_NM,
)

from lib_common.shared_flds import (
    SEC_TYPE,
    SEC_TYPE_FLD
)

ACRONYM = 'acronym'
DEFINITION = 'definition'
SOURCE = 'source'
TERM = 'term'

TEST_FLD_NM = ACRONYM
TEST_FLD_DISP_NM = 'Acronym'

GLOSSARY_FIELDS = {
    TERM: {
        DISP_NAME: 'Term',
        IS_KEY_FLD: 1,
    },
    ACRONYM: {
        DISP_NAME: TEST_FLD_DISP_NM,
        DESCR: 'The acronym or abbreviation for this entry.',
    },
    DEFINITION: {
        DISP_NAME: 'Definition',
        MARKDOWN: 1,
    },
    SOURCE: {
        DISP_NAME: 'Source',
        DESCR: 'The source of the entry.',
    },
    SEC_TYPE: SEC_TYPE_FLD,
    MORE_INFO: {
        DISP_NAME: MORE_INFO_DISP_NM,
        DESCR: 'A link to more information.',
        MARKDOWN: 1,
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
