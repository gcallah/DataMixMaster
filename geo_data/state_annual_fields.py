from common.form_filler import (  # noqa F401
    DESCR, DISP_NAME
)

import common.fields as cflds

from common.fields import (  # noqa F401
    FLD_TYPE,
    HOVER,
    INT,
    IS_KEY_FLD,
    LINK,
    LINK_ACTIVATE,
    MARKDOWN,
    MORE_INFO,
    MORE_INFO_DISP_NM,
    VAL,
)

from api_server.consts import (  # noqa F401
    GEO_DATA,
)

from geo_data.state_fields import (
    STATE_CODE,
)

STATE_ANN_FIELDS = {
    STATE_CODE: {
        # DISP_NAME: STATE_CODE_DISP_NM,
        DESCR: 'The code for the region',
        IS_KEY_FLD: 1,
    },
}


def get_flds() -> dict:
    return STATE_ANN_FIELDS


def get_fld_names() -> list:
    return cflds.get_fld_names(STATE_ANN_FIELDS)


def get_disp_name(fld_nm: str) -> dict:
    return cflds.get_disp_name(STATE_ANN_FIELDS, fld_nm)


def main():
    print(f'{get_flds()=}')


if __name__ == '__main__':
    main()
