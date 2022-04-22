"""
This module provides caching for data sources and categories.
"""
from abc import ABC, abstractmethod

import data.cats as db_cat
import datasource.data_source as dsrc
import datasource.category as cat

A_KNOWN_CAT_CODE = db_cat.A_KNOWN_CAT_CODE


class Repo(ABC):
    def __init__(self):
        self.docs = {}

    def __str__(self):
        ret = ''
        for doc in self.docs:
            ret += f'{doc}\n'
        return ret

    def __repr__(self):
        return str(self)

    def __len__(self):
        return len(self.docs)

    def insert(self, doc_id, doc):
        self.docs[doc_id] = doc

    def __contains__(self, doc_id):
        return doc_id in self.docs

    def remove(self, doc_id):
        del self.docs[doc_id]

    def clear(self):
        return self.docs.clear()

    def get_doc(self, doc_id):
        return self.docs.get(doc_id, None)

    @abstractmethod
    def load_all(self):
        pass

    def fetch_all(self):
        return self.docs


class Categories(Repo):
    def __init__(self):
        """
        Since the cats collection is small, we will load all automatically.
        """
        print('Calling super of cats')
        super().__init__()
        print('Calling cats load all')
        self.load_all()

    def load_all(self):
        print('In cats load all')
        cats = db_cat.fetch_cats()
        for categ in cats:
            print(f'Inserting {categ=} in cats')
            self.insert(cat.Category(categ[db_cat.CAT_CODE],
                                     categ[db_cat.CAT_NM]))

    def insert(self, categ):
        if not isinstance(categ, cat.Category):
            raise TypeError('Invalid type for category repo: '
                            + f'{type(categ)=}')
        else:
            super().insert(categ.get_id(), categ)

    def fetch_all(self):
        cats = []
        for categ in self.docs:
            cats.append(db_cat.create_cat_rec(categ.get_id(), categ.get_descr()))
        return cats


class DataSources(Repo):
    def __init__(self):
        super().__init__()

    def insert(self, data_src):
        if not isinstance(data_src, dsrc.DataSource):
            raise TypeError('Invalid type for data source repo: '
                            + f'{type(data_src)=}')
        else:
            super().insert(data_src.get_id(), data_src)

    def load_all(self):
        """
        Just something to make this not abstract for the moment!
        """
        pass


CATS = Categories()


def fetch_cats():
    return CATS.fetch_all()
