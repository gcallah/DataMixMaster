
"""
Interface to the Area Median Income data store.
"""

import backendcore.data.db_connect as dbc
import data.query as qry

from geo_data.county_query import get_county_nm

from geo_data.ami_fields import (
    AMI,
    COUNTY_NM,
    FIPS,
    STATE,
    YEAR,
)

AMI_DB = dbc.HMDA_DB
AMI_COLLECT = 'ami'

SUCCESS = 0
AMI_EXISTS = -1
AMI_DOESNT_EXIST = -2


def get_ami(year: int, fips: str):
    """
    year/fips must be unique in our db, so we can fetch a unique
    record based on just the combo.
    """
    db_nm = dbc.setup_connection(AMI_DB)
    rec = dbc.fetch_one(db_nm, AMI_COLLECT,
                        filters={YEAR: year, FIPS: fips})
    if rec is None:
        return None
    else:
        ret = rec.get(AMI, None)
        return ret


def get_year_filter(years: list):
    if (years is not None and len(years) > 0):
        int_years = []
        for year in years:
            int_years.append(int(year))
        return dbc.create_in_filter(YEAR, int_years)
    else:
        return {}


def get_state_filter(states: list):
    if (states is not None and len(states) > 0):
        return dbc.create_in_filter(STATE, states)
    else:
        return {}


def get_county_filter(counties: list):
    if (counties is not None and len(counties) > 0):
        return dbc.create_in_filter(FIPS, counties)
    else:
        return {}


def fetch_list(params={}):
    """
    Fetch all AMIs: returns a list.
    One day we might look to do this without a loop to get county names, but
    that only adds a constant factor and there are only ~3000 rows.
    """
    db_nm = dbc.setup_connection(AMI_DB)
    state_filter = get_state_filter(params.get(STATE))
    year_filter = get_year_filter(params.get(YEAR))
    county_filter = get_county_filter(params.get(FIPS))
    filters = state_filter | year_filter | county_filter
    amis = dbc.select(db_nm, AMI_COLLECT, no_id=False,
                      filters=filters,
                      sort=dbc.ASC, sort_fld=YEAR)
    for ami in amis:
        county_nm = get_county_nm(ami[FIPS])
        ami[COUNTY_NM] = county_nm
    return amis


def fetch_dict(params={}):
    return qry.list_to_dict(dbc.DB_ID, fetch_list(params=params))


def add(year: int, fips: str, state: str, ami: int):
    """
    Creates a new AMI.
    Used for tests right now.
    If an ami already has the given fips, return AMI_EXISTS.
    Otherwise, return SUCCESS
    """
    db_nm = dbc.setup_connection(AMI_DB)
    if ami_exists(year, fips):
        return AMI_EXISTS
    else:
        return dbc.insert_doc(db_nm, AMI_COLLECT, {
                                  YEAR: year,
                                  FIPS: fips,
                                  STATE: state,
                                  AMI: ami,
            }
        )


def delete(year: int, fips: str):
    """
    Deletes a AMI.
    Used for tests right now.
    If the AMI fips doesn't exist,
        return AMI_DOESNT_EXIST.
    Otherwise, return SUCCESS
    """
    db_nm = dbc.setup_connection(AMI_DB)
    if not ami_exists(year, fips):
        return AMI_DOESNT_EXIST
    else:
        dbc.del_one(db_nm, AMI_COLLECT, {YEAR: year, FIPS: fips})
        return SUCCESS


def exists(year: int, fips: str):
    """
    Is a AMI with this fips already in the AMI DB?
    Returns True if so, else False.
    """
    return get_ami(year, fips) is not None


def ami_exists(year: int, fips: str):
    """
    Deprecated: use exists()
    """
    return exists(year, fips)


def main():
    """
    Interactive test for ami data interface.
    """
    print(fetch_list())
    print(f'{get_ami(2018, "78030")=}')


if __name__ == '__main__':
    main()
