"""
This is our interface to our county data.
We never expect our users to add or delete county,
so we make no provisions for that.
"""
import data.db_connect as dbc

SUCCESS = 0
COUNTY_DOESNT_EXIST = -2

COUNTY_DB = dbc.GEO_DB
COUNTY_COLLECT = 'USCounties'
FIPS_CODE = 'fips_code'
FIPS_LEN = 5
COUNTY_NM = 'name'
STATE = 'state'
STATE_LEN = 2

TEST_COUNTY = {
    STATE: 'XY',
    COUNTY_NM: 'Xanadu',
    FIPS_CODE: '9' * FIPS_LEN,
}


def fetch_counties():
    """
    Fetch all counties: returns a list.
    """
    db_nm = dbc.setup_connection(COUNTY_DB)
    return dbc.fetch_all(db_nm, COUNTY_COLLECT,
                         sort=dbc.ASC, sort_fld=COUNTY_NM)


def fetch_counties_as_state_dict():
    """
    This will return a dictionary of counties organized by state.
    """
    state_dict = {}
    for county in fetch_counties():
        this_county = {
            county[FIPS_CODE]: county[COUNTY_NM]
        }
        this_state = county[STATE]
        if this_state not in state_dict:
            state_dict[this_state] = this_county
        else:
            state_dict[this_state].update(this_county)
    return state_dict


"""
Right now add and del county are only used by tests, and
so don't need tests themselves.
"""


def add_county(county):
    db_nm = dbc.setup_connection(COUNTY_DB)
    return dbc.insert_doc(db_nm, COUNTY_COLLECT, county)


def del_county(county):
    db_nm = dbc.setup_connection(COUNTY_DB)
    return dbc.del_one(db_nm, COUNTY_COLLECT, county)


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of county data module.")
    # print(f'{fetch_counties()=}')
    print(f'{fetch_counties_as_state_dict()=}')


if __name__ == '__main__':
    main()
