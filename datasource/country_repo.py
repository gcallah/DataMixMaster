
"""
Our country data repo.
"""

import data.countries as db_cnt
import datasource.country as cnt
import datasource.data_repo as repo


class Countries(repo.Repo):
    def __init__(self):
        """
        Loads all countries automatically.
        """
        super().__init__()
        self.load_all()

    def _new_country(self, doc_id, doc):
        return cnt.Country(doc_id, doc)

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

    def fetch_dict(self):
        cnts = {}
        for (cnt_id, country) in self.docs.items():
            cnts[cnt_id] = country.get_descr()
        return cnts


countries = Countries()


def country_exists(cnt_code):
    return cnt_code in countries


def fetch_countries():
    """
    I suspect we only need these as a dict!
    """
    return countries.fetch_dict()
