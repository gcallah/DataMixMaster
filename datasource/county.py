"""
A very simple class to describe our states.
"""
import re

from geo_data.county_query import (  # noqa F401
    FIPS_CODE, COUNTY_NM, STATE, FIPS_LEN, STATE_LEN,
)

from datasource.repo_obj import RepoObj


class County(RepoObj):
    def __init__(self, fips: str, name: str, state: str):
        """
        """
        super().__init__()
        if not re.search(r'^[A-Z]{' + str(STATE_LEN) + '}$', state):
            raise ValueError(f'Invalid state: {state=}')
        self.flds[STATE] = state
        if not re.search(r'^[0-9]{' + str(FIPS_LEN) + '}$', fips):
            raise ValueError(f'Invalid fips: {fips=}')
        self.flds[FIPS_CODE] = fips
        self.flds[COUNTY_NM] = name

    def __str__(self):
        return (f'{self.flds[FIPS_CODE]}: '
                + f'{self.flds[COUNTY_NM]}, {self.flds[STATE]}')

    def get_id(self):
        return self.flds[FIPS_CODE]

    def get_descr(self):
        return self.flds[COUNTY_NM]
