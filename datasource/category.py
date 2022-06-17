
"""
A very simple class to describe our categories.
"""
import common.to_json as tjs
from data.cats import CAT_CODE, CAT_NM


class Category():
    def __init__(self, code: str, name: str):
        """
        We prepend our fields here with `cat_` since I think we will want to
        map them to the DB automatically.
        """
        self.flds = {}
        self.flds[CAT_CODE] = code
        self.flds[CAT_NM] = name

    def get_id(self):
        return self.flds[CAT_CODE]

    def get_descr(self):
        return self.flds[CAT_NM]

    def to_json(self):
        return tjs.to_json(self)

    def get_dict(self):
        return self.flds

    def __getitem__(self, key):
        # to help return list of dict cats:
        return self.flds[key]
