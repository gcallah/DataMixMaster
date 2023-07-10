import data.db_connect as dbc

LIMIT = 10
COLLECTION = "USCensusTractsRaw"

STATE_CODE = 'FIPS_state_code'
STATE_CODE_V = '$' + STATE_CODE
COUNTY_CODE = 'FIPS_county_code'
COUNTY_CODE_V = '$' + COUNTY_CODE


def load_census_data():
    dbc.connectDB()

    # These are the fields we want to get back. Putting them in an array to
    # make the projection a little bit cleaner
    flds_to_incld = [STATE_CODE, COUNTY_CODE, 'Total_persons',
                     'Total_households']

    # Choosing to not include the ID
    proj_flds = {dbc.DB_ID: 0}

    # Looping over the previously made
    for fld in flds_to_incld:
        proj_flds[fld] = 1

    '''
    This example shows 3 different pipeline stages:
    1. The first stage, the limit stage sets how many documents from the
        previous stage are sent to the next stage.
    2. The project stage selects which specific fields are sent or are
        excluded from the next stage. Here all the fields in "flds_to_incld"
        are set to 1, thus including them, and automatically excluding the
        rest. We also set DB_ID to 0 to exclude it, since its always
        automatically included unless told otherwise.
    3. The set stage allows us to set the value of a field, or create a new
        field if it does not yet exist. Here I just concatinatedd the two
        string values of the state code and the county code.
    '''

    PIPELINE = [{'$limit': LIMIT},
                {'$project': proj_flds},
                {'$set': {'state_and_county':
                          {'$concat': [STATE_CODE_V, COUNTY_CODE_V]}}}
                ]

    docs = dbc.aggregate(db_nm=dbc.GEO_DB,
                         collect_nm=COLLECTION,
                         pipeline=PIPELINE)

    for doc in docs:
        print(doc)


def main():
    load_census_data()


if __name__ == '__main__':
    main()
