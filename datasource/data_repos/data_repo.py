"""
This module provides caching for data sources and categories.
"""
from abc import ABC, abstractmethod

DICT = 'dict'
LIST = 'list'

LOAD_MSG = 'Loading all'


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


def load_repos():
    pass


def clear_repos():
    pass


def repos_are_loaded():
    pass


def main():
    print("Interactive test of data repo load.")


if __name__ == '__main__':
    main()
