
"""
Our county data repo.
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
        self.load_all()

    def _new_county(self, doc_id, doc):
        return ct.County(doc_id, doc[ct.COUNTY_NM], doc[ct.STATE])

    def insert(self, county):
        if not isinstance(county, ct.County):
            raise TypeError('Invalid type for county repo: '
                            + f'{type(county)=}')
        else:
            super().insert(county.get_id(), county)

    def load_all(self):
        print(f'{repo.LOAD_MSG} counties')
        self.counties_by_state = cqry.fetch_counties_by_state()
        counties = cqry.fetch_counties_as_dict()
        for fips in counties:
            self.insert(self._new_county(fips, counties[fips]))

    def get_counties_by_state(self):
        return self.counties_by_state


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


def county_exists(fips: str):
    return fips in counties


def fetch_counties_by_state():
    if not counties:
        load_repos()
    return counties.get_counties_by_state()


def fetch_county(fips: str):
    if not counties:
        load_repos()
    return counties.get_doc(fips)


def get_county_nm(fips: str):
    county = fetch_county(fips)
    if county:
        return county[cqry.COUNTY_NM]
    else:
        return None


def fetch_counties(fmt=DICT):
    if not counties:
        load_repos()
    if fmt == DICT:
        return counties.fetch_dict()
    elif fmt == LIST:
        return counties.fetch_list()


def main():
    print("Interactive test of county repo load.")
    fetch_counties()
    county = fetch_county("16001")
    print(str(county))
    print(fetch_counties_by_state())


if __name__ == '__main__':
    main()
