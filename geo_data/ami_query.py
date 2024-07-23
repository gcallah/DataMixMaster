
"""
Interface to the Area Median Income data store.
"""

import backendcore.data.db_connect as dbc
import backendcore.data.query as qry

from geo_data.county_query import get_county_nm
from backendcore.data.caching import get_cache
from data.multikey_caching import needs_multikey_cache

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


def needs_ami_cache(fn):
    return needs_multikey_cache(fn, AMI_COLLECT, AMI_DB,
                                AMI_COLLECT, key_fld=YEAR,
                                secondary_key_fld=FIPS, sort_fld=YEAR)


@needs_ami_cache
def get_ami(year: int, fips: str):
    """
    year/fips must be unique in our db, so we can fetch a unique
    record based on just the combo.
    """
    return get_cache(AMI_COLLECT).fetch_by_key(year, fips).get(AMI, None)


@needs_ami_cache
def fetch_list(params={}):
    """
    Fetch all AMIs: returns a list.
    One day we might look to do this without a loop to get county names, but
    that only adds a constant factor and there are only ~3000 rows.
    """
    ami_list = get_cache(AMI_COLLECT).fetch_list()
    final_list = []
    for ami in ami_list:
        to_add = True
        for key in params:
            if str(ami[key]) not in params[key]:
                to_add = False
        if to_add:
            county_nm = get_county_nm(ami[FIPS])
            ami[COUNTY_NM] = county_nm
            final_list.append(ami)

    return final_list


def fetch_dict(params={}):
    """
    Fetch dict in ami goes through an additional step of changing the key of
    the dict to a string combining the two unique keys of the data.
    """
    ami_dict = qry.list_to_dict_multi_key(YEAR, FIPS, fetch_list(params))
    new_dict = {}
    for ami_key in ami_dict:
        new_key = str(ami_key[0]) + str(ami_key[1])
        new_dict[new_key] = ami_dict[ami_key]
    return new_dict


@needs_ami_cache
def add(year: int, fips: str, state: str, ami: int):
    """
    Creates a new AMI.
    Used for tests right now.
    If an ami already has the given fips, return AMI_EXISTS.
    Otherwise, return SUCCESS
    """
    ami_dict = {
        YEAR: year,
        FIPS: fips,
        STATE: state,
        AMI: ami,
    }
    return get_cache(AMI_COLLECT).add(ami_dict)


@needs_ami_cache
def delete(year: int, fips: str):
    """
    Deletes a AMI.
    Used for tests right now.
    If the AMI fips doesn't exist,
        return AMI_DOESNT_EXIST.
    Otherwise, return SUCCESS
    """
    return get_cache(AMI_COLLECT).delete(year, fips)


def main():
    """
    Interactive test for ami data interface.
    """
    print(fetch_list())
    print(f'{get_ami(2018, "78030")=}')


if __name__ == '__main__':
    main()
