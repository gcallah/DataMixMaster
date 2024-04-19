"""
This is our interface to our census tract data.
"""
from functools import wraps

import backendcore.data.db_connect as dbc
from data.collection import DataCollection
import data.query as qry

from geo_data.census_tract_fields import (
    CENSUS_TRACT,
    COUNTY_CODE,
)

SUCCESS = 0
CTRACT_DOESNT_EXIST = -2

CTRACT_DB = dbc.GEO_DB
CTRACT_COLLECT = 'USCensusTracts'

ctract_collect = None


def needs_ctract_collection(fn):
    """
    Should be used to decorate any function that uses datacollection methods.
    """
    @wraps(fn)
    def wrapper(*args, **kwargs):
        global ctract_collect
        if not ctract_collect:
            ctract_collect = DataCollection(CTRACT_DB,
                                            CTRACT_COLLECT,
                                            key_fld=CENSUS_TRACT)
        return fn(*args, **kwargs)
    return wrapper


@needs_ctract_collection
def fetch_list():
    """
    Fetch all census tracts: returns a list
    """
    global ctract_collect
    ret = ctract_collect.fetch_list()
    return ret


@needs_ctract_collection
def fetch_dict():
    global ctract_collect
    return ctract_collect.fetch_dict()


def fetch_by_county(county_code):
    return qry.fetch_by_fld_val(COUNTY_CODE, county_code, fetch_dict())


@needs_ctract_collection
def fetch_by_code(code):
    global ctract_collect
    return ctract_collect.fetch_by_key(code)


def get_codes():
    ctracts = fetch_dict()
    print("running get_codes")
    return list(ctracts.keys())


"""
Right now add and del are only used by tests, and
so don't need tests themselves.
"""
TEST_CTRACT_CODE = '01009050200'
TEST_COUNTY_CODE = '01009'

TEST_CTRACT = {
    CENSUS_TRACT: TEST_CTRACT_CODE,
    COUNTY_CODE: TEST_COUNTY_CODE,
}


@needs_ctract_collection
def add(ctract_dict):
    global ctract_collect
    return ctract_collect.add(ctract_dict)


@needs_ctract_collection
def delete(ctract):
    global ctract_collect
    return ctract_collect.delete(ctract)


def preload():
    # This is a big table, so pre-load it.
    global ctract_list
    ctract_list = fetch_list()
    global ctract_dict
    ctract_dict = fetch_dict()


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of census tract data module.")
    print(f'{get_codes()=}')


if __name__ == '__main__':
    main()
