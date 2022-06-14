
"""
A very simple class to describe our categories.
"""
import common.to_json as tjs
from data.countries import CNTRY_CODE, CNTRY_NM, CNTRY_CODE2

A_GOOD_COUNTRY = 'BEL'


class Country():
    def __init__(self, code: str, name: str, code2: str):
        """
        We just need a few of the ISO fields for our purposes.
        To start, country name, 3-char code, and 2-char code.
        """
        self.flds = {}
        self.flds[CNTRY_CODE] = code
        self.flds[CNTRY_NM] = name
        self.flds[CNTRY_CODE2] = code2

    def get_id(self):
        return self.flds[CNTRY_CODE]

    def get_descr(self):
        return self.flds[CNTRY_NM]

    def get_code2(self):
        return self.flds[CNTRY_CODE2]

    def to_json(self):
        return tjs.to_json(self)

    def __getitem__(self, key):
        # to help return list of dict cats:
        return self.flds[key]
