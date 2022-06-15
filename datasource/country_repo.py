
"""
Our country data repo.
"""

import data.countries as db_cnt
import datasource.country as cnt
import datasource.data_repo as repo

DICT = repo.DICT
LIST = repo.LIST


class Countries(repo.Repo):
    def __init__(self):
        """
        Loads all countries automatically.
        """
        super().__init__()
        self.load_all()

    def _new_country(self, doc_id, doc):
        return cnt.Country(doc_id, doc[cnt.CNTRY_NM], doc[cnt.CNTRY_CODE2])

    def insert(self, country):
        if not isinstance(country, cnt.Country):
            raise TypeError('Invalid type for country repo: '
                            + f'{type(country)=}')
        else:
            super().insert(country.get_id(), country)

    def load_all(self):
        print(f'{repo.LOAD_MSG} countries')
        cnts = db_cnt.fetch_countries_as_dict()
        for cnt_id in cnts:
            self.insert(self._new_country(cnt_id, cnts[cnt_id]))


countries = Countries()


def country_exists(cnt_code):
    return cnt_code in countries


def fetch_countries(fmt=DICT):
    if fmt == DICT:
        return countries.fetch_dict()
    elif fmt == LIST:
        return countries.fetch_list()
