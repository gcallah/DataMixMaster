
"""
A very simple class to describe our categories.
"""
import common.to_json as tjs
from data.countries import CNTRY_CODE, CNTRY_NM

A_GOOD_COUNTRY = 'BEL'


class Country():
    def __init__(self, code: str, name: str):
        """
        We just need a few of the ISO fields for our purposes.
        To start, country name and 3-char code.
        """
        self.flds = {}
        self.flds[CNTRY_CODE] = code
        self.flds[CNTRY_NM] = name

    def get_id(self):
        return self.flds[CNTRY_CODE]

    def get_descr(self):
        return self.flds[CNTRY_NM]

    def to_json(self):
        return tjs.to_json(self)

    def __getitem__(self, key):
        # to help return list of dict cats:
        return self.flds[key]
