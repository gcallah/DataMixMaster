"""
A very simple class to describe our states.
"""
import re

from geo_data.county_query import (
    COUNTY_NM,
    FIPS,
    FIPS_LEN,
    STATE,
    STATE_LEN,
)

from datasource.repo_obj import RepoObj

TEST_STATE = 'CT'
TEST_NAME = 'Fairfield'
TEST_FIPS = '09001'

GOOD_FLDS = {
    COUNTY_NM: TEST_NAME,
    STATE: TEST_STATE,
    FIPS: TEST_FIPS,
}


class County(RepoObj):
    def __init__(self, fips: str, flds: dict):
        """
        """
        super().__init__()
        if not re.search(r'^[A-Z]{' + str(STATE_LEN) + '}$', flds[STATE]):
            raise ValueError(f'Invalid state: {flds[STATE]=}')
        if not re.search(r'^[0-9]{' + str(FIPS_LEN) + '}$', fips):
            raise ValueError(f'Invalid fips: {fips=}')
        self.flds = flds

    def __str__(self):
        return (f'{self.flds[FIPS]}: '
                + f'{self.flds[COUNTY_NM]}, {self.flds[STATE]}')

    def __repr__(self):
        s = ''
        for fld in self.flds:
            s += f'{fld}: {self.flds[fld]}\n'
        return s

    def get_id(self):
        return self.flds[FIPS]

    def get_descr(self):
        return self.flds[COUNTY_NM]
