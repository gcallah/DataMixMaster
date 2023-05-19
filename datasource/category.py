
"""
A very simple class to describe our categories.
"""
from data.cats import CAT_CODE, CAT_NM

from datasource.repo_obj import RepoObj


class Category(RepoObj):
    def __init__(self, code: str, name: str):
        """
        We prepend our fields here with `cat_` since I think we will want to
        map them to the DB automatically.
        """
        super().__init__()
        self.flds[CAT_CODE] = code
        self.flds[CAT_NM] = name

    def get_id(self):
        return self.flds[CAT_CODE]

    def get_descr(self):
        return self.flds[CAT_NM]
