
"""
A very simple class to describe our categories.
"""
from data.cats import CAT_CODE, CAT_NM


class Category():
    def __init__(self, code: str, name: str):
        """
        We prepend our fields here with `cat_` since I think we will want to
        map them to the DB automatically.
        """
        self.cat_code = code
        self.cat_name = name

    def get_id(self):
        return self.cat_code

    def get_descr(self):
        return self.cat_name

    def to_json(self):
        return (self.cat_code, self.cat_name)

    def __getitem__(self, key):
        # to help return list of dict cats:
        return self.__dict__[key]
