from backendcore.data.form_filler import (
    DESCR, DISP_NAME
)
import backendcore.data.fields as cflds
from backendcore.data.fields import (
    FLD_TYPE,
    FLOAT,
)

DATE = 'date'
DATE_DISP_NM = 'Date'
TEST_FLD_NM = DATE
TEST_FLD_DISP_NM = DATE_DISP_NM
ORIGINAL_UPB = 'original_upb'


FIELDS = {
    DATE: {
        DISP_NAME: DATE_DISP_NM,
    },
    ORIGINAL_UPB: {
        DISP_NAME: 'Original Unpaid Balance',
        DESCR: 'Original Unpaid Balance in dollars',
        FLD_TYPE: FLOAT,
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
