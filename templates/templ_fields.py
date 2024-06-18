from backendcore.data.form_filler import (
    DESCR, DISP_NAME
)
import backendcore.data.fields as cflds

SAMPLE_NAME = 'name'
SAMPLE_CODE = 'code'

TEST_FLD_NM = SAMPLE_CODE
TEST_FLD_DISP_NM = 'Sample Code'


SAMPLE_FIELDS = {
    SAMPLE_CODE: {
        DISP_NAME: TEST_FLD_DISP_NM,
        cflds.IS_KEY_FLD: 1,
    },
    SAMPLE_NAME: {
        DISP_NAME: 'Sample Name',
        DESCR: 'This is the field description.'
    },
}


def get_flds() -> dict:
    return SAMPLE_FIELDS


def get_fld_names() -> list:
    return cflds.get_fld_names(SAMPLE_FIELDS)


def get_disp_name(fld_nm: str) -> dict:
    return cflds.get_disp_name(SAMPLE_FIELDS, fld_nm)


def main():
    print(f'{get_flds()=}')


if __name__ == '__main__':
    main()
