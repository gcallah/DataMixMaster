
"""
Interface to the Area Median Income data store.
"""

import data.db_connect as dbc
from datasource.data_repos.us_county_repo import get_county_nm

from ami.fields import (
    YEAR, FIPS, AMI, STATE, COUNTY_NM,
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


def fetch_amis(params={}):
    """
    Fetch all AMIs: returns a list.
    One day we might look to do this without a loop to get county names, but
    that only adds a constant factor and there are only ~3000 rows.
    """
    db_nm = dbc.setup_connection(AMI_DB)
    states = params.get(fldsd.STATE)
    if (states is not None and len(states) > 0):
        states_filter = dbc.create_in_filter(fldsd.STATE, states)
    years = params.get(fldsd.YEAR)
    if (years is not None and len(years) > 0):
        for year in years:
            pass
        years_filter = dbc.create_in_filter(fldsd.STATE, states)
    amis = dbc.select(db_nm, AMI_COLLECT, no_id=True,
                      filters=params,
                      sort=dbc.ASC, sort_fld=FIPS)
    for ami in amis:
        ami[COUNTY_NM] = get_county_nm(ami[FIPS])
    return amis


def create_ami(year: int, fips: str, state: str, ami: int):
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


def del_ami(year: int, fips: str):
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


def ami_exists(year: int, fips: str):
    """
    Is a AMI with this fips already in the AMI DB?
    Returns True if so, else False.
    """
    return get_ami(year, fips) is not None


def main():
    """
    Interactive test for ami data interface.
    """
    print(fetch_amis())
    print(f'{get_ami(2018, "78030")=}')


if __name__ == '__main__':
    main()
