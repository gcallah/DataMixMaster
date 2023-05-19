
"""
Our county data repo.
"""

import data.counties as cnts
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
        self.load_all()

    def _new_county(self, doc_id, doc):
        return ct.County(doc_id, doc)

    def insert(self, county):
        if not isinstance(county, ct.County):
            raise TypeError('Invalid type for county repo: '
                            + f'{type(county)=}')
        else:
            super().insert(county.get_id(), county)

    def load_all(self):
        print(f'{repo.LOAD_MSG} counties')
        counties = cnts.fetch_counties()
        for fips in counties:
            self.insert(self._new_county(fips, counties[fips]))


def load_repos():
    """
    Load all repos for this module.
    """
    global counties
    if not counties:
        counties = Counties()


def clear_repos():
    global counties
    counties = None


def repos_are_loaded():
    if not counties:
        return False
    else:
        return counties.is_loaded()


def county_exists(fips_code):
    return fips_code in counties


def fetch_counties(fmt=DICT):
    if not counties:
        load_repos()
    if fmt == DICT:
        return counties.fetch_dict()
    elif fmt == LIST:
        return counties.fetch_list()


def main():
    print("Interactive test of county repo load.")
    print(f'{fetch_counties()=}')


if __name__ == '__main__':
    main()
