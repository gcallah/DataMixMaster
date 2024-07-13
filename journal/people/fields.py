from backendcore.data.form_filler import (
    DESCR,
    DISP_NAME
)
import backendcore.data.fields as cflds

from common.constants import (
    EMAIL,
)

import journal.people.roles as rls

AFFILIATION = 'affiliation'
NAME = cflds.NAME
USER_ID = 'user_id'


TEST_FLD_NAME = NAME
NAME_DISP = 'Name'
TEST_FLD_DISP_NAME = NAME_DISP
SAMPLE_NAME = 'Elen Callahan'

FIELDS = {
    NAME: {
        DISP_NAME: NAME_DISP,
    },
    EMAIL: {
        DISP_NAME: 'Email',
    },
    USER_ID: {
        DISP_NAME: 'User ID',
    },
    AFFILIATION: {
        DISP_NAME: 'Affiliation',
    },
    rls.AU: {
        DISP_NAME: rls.AUTHOR,
        DESCR: "Is this person an author with SFJ?"
    },
    rls.ED: {
        DISP_NAME: rls.EDITOR,
        DESCR: "Is this person an editor with SFJ?"
    },
    rls.RE: {
        DISP_NAME: rls.REFEREE,
        DESCR: "Is this person a referee with SFJ?"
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
