import backendcore.data.db_connect as dbc

from geo_data.census_tract_fields import (
    YEAR,
    STATE_FIPS,
    COUNTY_CODE,
    CENSUS_TRACT,
    TOT_HOUSEHOLDS,
    TOT_PEOPLE,
    TOT_MALES,
    TOT_FEMALES,
    MSA_CODE,
    WHITES,
    BLACKS,
    ASIANS,
    INDIANS,
    ISLANDS,
    AVG_INCOME,
    WHITE_AVG_INCOME,
    BLACK_AVG_INCOME,
    HISP_AVG_INCOME,
    INC_BELOW_POV,
    HHOLD_BELOW_POV,
)

LIMIT = 1000000
RAW_COLLECT = 'USCensusTractsRaw'
NEW_COLLECT = 'USCensusTracts'


def val_from_fld(fld_nm):
    return '$' + fld_nm


RAW_YEAR = 'HMDA/CRA_collection_year'
YEAR_VAL = val_from_fld(RAW_YEAR)
RAW_MSA = 'MSA/MD_Code'
MSA_VAL = val_from_fld(RAW_MSA)
RAW_STATE = 'FIPS_state_code'
STATE_VAL = val_from_fld(RAW_STATE)
RAW_COUNTY = 'FIPS_county_code'
COUNTY_VAL = val_from_fld(RAW_COUNTY)
RAW_CENSUS_TRACT = 'Census_tract__Implied_decimal_point_'
CENSUS_TRACT_VAL = val_from_fld(RAW_CENSUS_TRACT)
RAW_TOT_PERSONS = 'Total_persons'
TOT_PERSONS_VAL = val_from_fld(RAW_TOT_PERSONS)
RAW_TOT_HOUSEHOLDS = 'Total_households'
TOT_HOUSEHOLDS_VAL = val_from_fld(RAW_TOT_HOUSEHOLDS)
RAW_TOT_FEMALES = 'Total_female_population'
TOT_FEMALES_VAL = val_from_fld(RAW_TOT_FEMALES)
RAW_TOT_MALES = 'Total_male_population'
TOT_MALES_VAL = val_from_fld(RAW_TOT_MALES)
RAW_WHITE = 'Total_population_White'
WHITE_VAL = val_from_fld(RAW_WHITE)
RAW_BLACK = 'Total_population_Black/African_American'
BLACK_VAL = val_from_fld(RAW_BLACK)
RAW_ASIAN = 'Total_population_Asian'
ASIAN_VAL = val_from_fld(RAW_ASIAN)
RAW_INDIAN = 'Total_population_American_Indian_or_Alaska_native'
INDIAN_VAL = val_from_fld(RAW_INDIAN)
RAW_ISLAND = 'Total_population_Native_Hawaiian_or_other_Pacific_Islander'
ISLAND_VAL = val_from_fld(RAW_ISLAND)
RAW_AVG_INCOME = 'Average_family_income_All_races'
AVG_INCOME_VAL = val_from_fld(RAW_AVG_INCOME)
H_AND_NH = '(Hispanic_and_non_Hispanic)'
RAW_WHITE_AVG_INCOME = f'Average_family_income_White_{H_AND_NH}'
WHITE_AVG_INCOME_VAL = val_from_fld(RAW_WHITE_AVG_INCOME)
RAW_BLACK_AVG_INCOME = f'Average_family_income_Black_{H_AND_NH}'
BLACK_AVG_INCOME_VAL = val_from_fld(RAW_BLACK_AVG_INCOME)
RAW_HISP_AVG_INCOME = 'Average_family_income_Hispanic'
HISP_AVG_INCOME_VAL = val_from_fld(RAW_HISP_AVG_INCOME)
RAW_INC_BELOW_POV = 'Population_where_income_is_below_poverty_level'
INC_BELOW_POV_VAL = val_from_fld(RAW_INC_BELOW_POV)
RAW_HHOLD_BELOW_POV = 'Total_households_with_income_below_poverty_level'
HHOLD_BELOW_POV_VAL = val_from_fld(RAW_HHOLD_BELOW_POV)

INCLUDE_FLDS = [
    RAW_CENSUS_TRACT,
    RAW_COUNTY,
    RAW_MSA,
    RAW_STATE,
    RAW_TOT_HOUSEHOLDS,
    RAW_TOT_PERSONS,
    RAW_TOT_MALES,
    RAW_TOT_FEMALES,
    RAW_YEAR,
    RAW_WHITE,
    RAW_BLACK,
    RAW_ASIAN,
    RAW_INDIAN,
    RAW_ISLAND,
    RAW_AVG_INCOME,
    RAW_WHITE_AVG_INCOME,
    RAW_BLACK_AVG_INCOME,
    RAW_HISP_AVG_INCOME,
    RAW_INC_BELOW_POV,
    RAW_HHOLD_BELOW_POV,
]


def load_census_data():
    dbc.connectDB()

    # These are the fields we want to get back. Putting them in an array to
    # make the projection a little bit cleaner
    # Choosing to not include the ID
    proj_flds = {dbc.DB_ID: 0}

    # Looping over the previously made
    for fld in INCLUDE_FLDS:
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
        field if it does not yet exist. Here I just concatenated the two
        string values of the state code and the county code.
    '''

    PIPELINE = [
        {'$limit': LIMIT},
        {'$project': proj_flds},
        {
            '$set': {
                YEAR: YEAR_VAL,
                MSA_CODE: MSA_VAL,
                COUNTY_CODE: {
                    '$concat': [
                        STATE_VAL,
                        COUNTY_VAL,
                    ]
                },
                CENSUS_TRACT: {
                    '$concat': [
                        STATE_VAL,
                        COUNTY_VAL,
                        CENSUS_TRACT_VAL,
                    ]
                },
                STATE_FIPS: STATE_VAL,
                TOT_HOUSEHOLDS: TOT_HOUSEHOLDS_VAL,
                TOT_PEOPLE: TOT_PERSONS_VAL,
                TOT_MALES: TOT_MALES_VAL,
                TOT_FEMALES: TOT_FEMALES_VAL,
                WHITES: WHITE_VAL,
                BLACKS: BLACK_VAL,
                ASIANS: ASIAN_VAL,
                INDIANS: INDIAN_VAL,
                ISLANDS: ISLAND_VAL,
                AVG_INCOME: AVG_INCOME_VAL,
                WHITE_AVG_INCOME: WHITE_AVG_INCOME_VAL,
                BLACK_AVG_INCOME: BLACK_AVG_INCOME_VAL,
                HISP_AVG_INCOME: HISP_AVG_INCOME_VAL,
                INC_BELOW_POV: INC_BELOW_POV_VAL,
                HHOLD_BELOW_POV: HHOLD_BELOW_POV_VAL,
            },
        },
        {
            '$unset': [
                    RAW_CENSUS_TRACT,
                    RAW_COUNTY,
                    RAW_MSA,
                    RAW_STATE,
                    RAW_TOT_HOUSEHOLDS,
                    RAW_TOT_PERSONS,
                    RAW_TOT_MALES,
                    RAW_TOT_FEMALES,
                    RAW_YEAR,
                    RAW_WHITE,
                    RAW_BLACK,
                    RAW_ASIAN,
                    RAW_INDIAN,
                    RAW_ISLAND,
                    RAW_AVG_INCOME,
                    RAW_WHITE_AVG_INCOME,
                    RAW_BLACK_AVG_INCOME,
                    RAW_HISP_AVG_INCOME,
                    RAW_INC_BELOW_POV,
                    RAW_HHOLD_BELOW_POV,
                ],
        },
        {'$merge': {'into': NEW_COLLECT}}
    ]

    dbc.aggregate(db_nm=dbc.GEO_DB,
                  collect_nm=RAW_COLLECT,
                  pipeline=PIPELINE)


def main():
    load_census_data()


if __name__ == '__main__':
    main()
