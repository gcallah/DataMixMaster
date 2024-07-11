from backendcore.data.form_filler import (
    # DESCR,
    DISP_NAME
)
import backendcore.data.fields as cflds

import journal.people.roles as rls

NAME = cflds.NAME


TEST_FLD_NAME = NAME
NAME_DISP = 'Name'
TEST_FLD_DISP_NAME = NAME_DISP
SAMPLE_NAME = 'Elen Callahan'

FIELDS = {
    NAME: {
        DISP_NAME: 'Name',
    },
    rls.AU: {
        DISP_NAME: rls.AUTHOR,
    },
    rls.ED: {
        DISP_NAME: rls.EDITOR,
    },
    rls.RE: {
        DISP_NAME: rls.REFEREE,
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
