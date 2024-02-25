import backendcore.data.db_connect as dbc

from common.api_consts import (
    ACTIVE,
    API_ID,
    API_SUBSET,
    CAT_CODE,
    CAT_CODE2,
    COUNTRY,
    DESCR,
    END_DATE,
    NAME,
    START_DATE,
    STATE_CODE,
    STYPE,
)

from ETL.extract import LEG_API

INCLUDE_FLDS = [
    ACTIVE,
    API_ID,
    API_SUBSET,
    CAT_CODE,
    CAT_CODE2,
    COUNTRY,
    DESCR,
    END_DATE,
    NAME,
    START_DATE,
    STATE_CODE,
    STYPE,
]

DSRC_ID = 'dsrc_id'
DSRC_TYPE = 'dsrc_type'
FREQ = 'freq'
SUBSET = 'subset'

LIMIT = 10000

SRC_COLLECT = 'APIs'
NEW_COLLECT = 'DataSources'


def val_from_fld(fld_nm):
    return '$' + fld_nm


SUBSET_VAL = val_from_fld(API_SUBSET)
DSRC_ID_VAL = val_from_fld(API_ID)
FREQ_VAL = val_from_fld(STYPE)


def create_data_sources():
    dbc.connectDB()
    # These are the fields we want to get back. Putting them in an list to
    # make the projection a little bit cleaner.
    # Don't include the ID.
    proj_flds = {dbc.DB_ID: 0}
    for fld in INCLUDE_FLDS:
        proj_flds[fld] = 1
    '''
    Here we have 4 different pipeline stages:
    1. The the limit stage sets how many documents are processed.
    2. The project stage selects which specific fields are sent or are
        excluded from the next stage. Here all the fields in "flds_to_incld"
        are set to 1, thus including them, and automatically excluding the
        rest. We also set DB_ID to 0 to exclude it, since its always
        automatically included unless told otherwise.
    3. The set stage allows us to set the value of a field, or create a new
        field if it does not yet exist. Here I just concatenated the two
        string values of the state code and the county code.
    4. The unset stage allows us to eliminate fields.
    '''
    PIPELINE = [
        # it is useful to have a limit to help debug on small runs!
        {'$limit': LIMIT},
        {'$project': proj_flds},
        {
            '$set': {
                DSRC_ID: DSRC_ID_VAL,
                DSRC_TYPE: LEG_API,
                FREQ: FREQ_VAL,
                SUBSET: SUBSET_VAL,
            },
        },
        {
            '$unset': [
                API_ID,
                API_SUBSET,
                STYPE,
            ],
        },
        {'$merge': {'into': NEW_COLLECT}}
    ]
    dbc.aggregate(db_nm=dbc.API_DB,
                  collect_nm=SRC_COLLECT,
                  pipeline=PIPELINE)


def main():
    create_data_sources()


if __name__ == '__main__':
    main()
