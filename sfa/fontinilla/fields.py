from backendcore.common.constants import (
    OBJ_ID_NM,
)
from backendcore.data.form_filler import (
    DESCR,
    DISP_NAME
)
import backendcore.data.fields as cflds

DAILY = 'daily'
DATE = 'cflds.DATE'
EOD_INDEX = 'eod_index'
INDEX = 'index'
MONTHLY = 'monthly'
MTD = 'mtd'
ONE_YEAR = 'one_year'
QTD = 'qtd'
THREE_YEAR = 'three_year'
WEEKLY = 'weekly'
YTD = 'ytd'

TEST_FLD_NM = DATE
TEST_FLD_DISP_NM = 'Date'


FIELDS = {
    OBJ_ID_NM: {
        DISP_NAME: '',
        cflds.HIDDEN: True,
    },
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
        DESCR: 'Day over day index total return.'
    },
    WEEKLY: {
        DISP_NAME: 'Weekly',
        DESCR: 'Week over week index total return.'
    },
    MONTHLY: {
        DISP_NAME: 'Monthly',
        DESCR: 'Month over month index total return.'
    },
    MTD: {
        DISP_NAME: 'Mtd',
        DESCR: 'Month-to-date index total return.'
    },
    QTD: {
        DISP_NAME: 'Qtd',
        DESCR: 'Quarter-to-date index total return.'
    },
    YTD: {
        DISP_NAME: 'Ytd',
        DESCR: 'Year-to-date index total return.'
    },
    ONE_YEAR: {
        DISP_NAME: 'One year',
        DESCR: 'Year-over-year index total return.'
    },
    THREE_YEAR: {
        DISP_NAME: 'Three year',
        DESCR: 'Three-year index total return (annualized).'
    },
    EOD_INDEX: {
        DISP_NAME: 'Eod index',
        DESCR: 'End-of-day index value.'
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
