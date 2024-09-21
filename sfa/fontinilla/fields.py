from backendcore.data.form_filler import (
    DESCR,
    DISP_NAME
)
import backendcore.data.fields as cflds

DAILY = 'daily'
DATE = 'cflds.DATE'
INDEX = 'index'
MONTHLY = 'monthly'
WEEKLY = 'weekly'

TEST_FLD_NM = DATE
TEST_FLD_DISP_NM = 'Date'


FIELDS = {
    DATE: {
        DISP_NAME: TEST_FLD_DISP_NM,
    },
    INDEX: {
        DISP_NAME: 'Index',
        DESCR: 'Index/Subindex name within the CRTx suite. '
               + 'CRTx is a registered trademark of Mark Fontinilla & Co.'
    },
    DAILY: {
        DISP_NAME: 'Daily',
        DESCR: 'Day over day Index total return. '
               + 'CRTx is a registered trademark of Mark Fontinilla & Co.'
    },
    WEEKLY: {
        DISP_NAME: 'Weekly',
        DESCR: 'Week over week Index total return. '
               + 'CRTx is a registered trademark of Mark Fontinilla & Co.'
    },
    MONTHLY: {
        DISP_NAME: 'Monthly',
        DESCR: 'Month over month Index total return. '
               + 'CRTx is a registered trademark of Mark Fontinilla & Co.'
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
