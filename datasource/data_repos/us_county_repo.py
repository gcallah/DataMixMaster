"""
Our county data repo.
We would like the repos to have the same function calls that are used
to get the data straight from the database.
In the process of cutting over to that at present.
"""

import geo_data.county_query as cqry

import datasource.county as ct
import datasource.data_repos.data_repo as repo

DICT = repo.DICT
LIST = repo.LIST


counties = None


class Counties(repo.Repo):
    def __init__(self):
        """
        Loads all counties automatically.
        """
        super().__init__()
        self.counties_by_state = {}
        # when we need the counties in a choice field, by state:
        self.county_choices = {}
        self.load_all()

    def _new_county(self, doc_id, doc):
        return ct.County(doc_id, doc)

    def insert(self, county):
        if not isinstance(county, ct.County):
            raise TypeError('Invalid type for county repo: '
                            + f'{type(county)=}')
        else:
            super().insert(county.get_id(), county)

    def fetch_dict(self):
        ret = {}
        for fips in self.docs:
            ret[fips] = self.docs[fips].to_json()
        return ret

    def load_all(self):
        print(f'{repo.LOAD_MSG} counties')
        counties = cqry.fetch_counties_as_dict()
        for fips in counties:
            county = counties[fips]
            self.insert(self._new_county(fips, county))
            state = county[ct.STATE]
            if state not in self.counties_by_state:
                self.counties_by_state[state] = {}
            self.counties_by_state[state][fips] = county
            if state not in self.county_choices:
                self.county_choices[state] = {}
            self.county_choices[state][fips] = county[ct.COUNTY_NM]

    def get_counties_by_state(self, state):
        return self.counties_by_state[state]

    def get_county_choices(self):
        return self.county_choices


def load_repos():
    """
    Load all repos for this module.
    """
    global counties
    if not counties:
        counties = Counties()
    return counties


def clear_repos():
    global counties
    counties = None


def repos_are_loaded():
    if not counties:
        return False
    else:
        return counties.is_loaded()


def load_if_needed():
    if not counties:
        load_repos()


def county_exists(fips: str):
    load_if_needed()
    return fips in counties


def get_county_choices():
    load_if_needed()
    return counties.get_county_choices()


def fetch_counties_by_state(state):
    load_if_needed()
    return counties.get_counties_by_state(state)


def fetch_county(fips: str):
    load_if_needed()
    return counties.get_doc(fips)


def get_county_nm(fips: str):
    county = fetch_county(fips)
    if county:
        return county[cqry.COUNTY_NM]
    else:
        return None


def fetch_counties(fmt=DICT):
    load_if_needed()
    if fmt == DICT:
        return counties.fetch_dict()
    elif fmt == LIST:
        return counties.fetch_list()


"""
The following functions are bringing this module into naming conformity.
"""


def fetch_counties_as_dict(state=None):
    if not state:
        return fetch_counties()
    else:
        return fetch_counties_by_state(state)


def fetch_county_by_fips(fips: str):
    return fetch_county(fips).to_json()


def main():
    print("Interactive test of county repo load.")
    county_choices = get_county_choices()
    for state in county_choices:
        print(f'\n********\n{state}\n')
        print(f'{county_choices[state]}\n')
    print(f'{fetch_counties_by_state("CT")}\n\n')
    county = fetch_county_by_fips("09001")
    print(repr(county))
    print(fetch_counties_as_dict())


if __name__ == '__main__':
    main()
