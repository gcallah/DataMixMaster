"""
This module provides caching for data sources and categories.
"""
from abc import ABC, abstractmethod

import data.cats as db_cat
import datasource.category as cat

A_KNOWN_CAT_CODE = db_cat.A_KNOWN_CAT_CODE

DICT = 'dict'
LIST = 'list'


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

    def refresh(self):
        self.clear()
        self.load_all()

    def fetch_dict(self):
        return self.docs

    def fetch_list(self):
        pass


class Categories(Repo):
    def __init__(self):
        """
        Since the cats collection is small, we will load all automatically.
        """
        super().__init__()
        self.load_all()

    def _new_cat(self, doc_id, doc):
        return cat.Category(doc_id, doc)

    def load_all(self):
        print('In cats load all')
        cats = db_cat.fetch_cats_as_dict()
        for cat_id in cats:
            self.insert(self._new_cat(cat_id, cats[cat_id]))
        print(f'{cats=}')

    def load_one(self, doc_id):
        load_cat = db_cat.fetch_cat(doc_id)
        if load_cat:
            return self.insert(self._new_cat(doc_id, load_cat))
        else:
            return None

    def insert(self, categ):
        if not isinstance(categ, cat.Category):
            raise TypeError('Invalid type for category repo: '
                            + f'{type(categ)=}')
        else:
            super().insert(categ.get_id(), categ)

    def fetch_dict(self):
        cats = {}
        for (cat_id, categ) in self.docs.items():
            cats[cat_id] = categ.get_descr()
        return cats

    def fetch_list(self):
        cats = []
        for categ in self.docs.values():
            cats.append(db_cat.cat_as_dict(categ))
        return cats


cats = Categories()
print(f'{cats=}')


def cat_exists(cat_code):
    return cat_code in cats


def fetch_cats(fmt=DICT):
    if fmt == DICT:
        return cats.fetch_dict()
    elif fmt == LIST:
        return cats.fetch_list()


def load_cat(cat_code):
    return cats.load_one(cat_code)


def refresh_all():
    return cats.refresh()


def main():
    print("Interactive test of data repo load.")
    print(f'{cats=}')


if __name__ == '__main__':
    main()
