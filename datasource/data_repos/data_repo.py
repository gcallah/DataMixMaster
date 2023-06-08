"""
This module provides caching for data sources and categories.
"""
from abc import ABC, abstractmethod

import data.cats as db_cat
import datasource.category as cat

SOME_CAT_CODE = 'ANY_CODE'

DICT = 'dict'
LIST = 'list'

LOAD_MSG = 'Loading all'

cats = None


class Repo(ABC):
    def __init__(self):
        self.docs = {}
        self.as_dict = None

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

    def is_loaded(self):
        """
        We are assuming we never have a repo of size 0!
        """
        return len(self.docs) > 0

    def remove(self, doc_id):
        del self.docs[doc_id]

    def clear(self):
        print(f'Clearing cache {type(self).__name__=}')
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
        if self.as_dict:
            return self.as_dict
        else:
            ret = {}
            for (doc_id, doc) in self.docs.items():
                ret[doc_id] = doc.get_descr()
            self.as_dict = ret
            return ret

    def fetch_list(self):
        docs = []
        for doc in self.docs.values():
            docs.append(doc.get_dict())
        return docs


class Categories(Repo):
    def __init__(self):
        """
        Since the cats collection is small, we will load all automatically.
        We probably should move this into its own module.
        """
        super().__init__()
        self.load_all()

    def _new_cat(self, cat_code, cat_name):
        return cat.Category(cat_code, cat_name)

    def load_all(self):
        print(f'{LOAD_MSG} categories')
        cats = db_cat.fetch_cats_as_dict()
        for cat_code in cats:
            self.insert(self._new_cat(cat_code, cats[cat_code]))

    def load_one(self, cat_code):
        load_cat = db_cat.fetch_cat(cat_code)
        if load_cat:
            return self.insert(self._new_cat(cat_code, load_cat))
        else:
            return None

    def insert(self, categ):
        if not isinstance(categ, cat.Category):
            raise TypeError('Invalid type for category repo: '
                            + f'{type(categ)=}')
        else:
            super().insert(categ.get_id(), categ)


def load_repos():
    """
    Load all repos for this module.
    """
    global cats
    if not cats:
        cats = Categories()


def clear_repos():
    global cats
    cats = None


def repos_are_loaded():
    if not cats:
        return False
    else:
        return cats.is_loaded()


def cat_exists(cat_code):
    if not cats:
        load_repos()
    return cat_code in cats


def fetch_cats(fmt=DICT):
    if not cats:
        load_repos()
    if fmt == DICT:
        return cats.fetch_dict()
    elif fmt == LIST:
        return cats.fetch_list()


def refresh_all():
    cats.refresh()


def main():
    print("Interactive test of data repo load.")
    print(f'{fetch_cats()=}')


if __name__ == '__main__':
    main()
