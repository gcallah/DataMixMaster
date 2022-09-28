
"""
A very simple class to describe our states.
"""
import common.to_json as tjs
import data.states as db_sts
# constant forwarding:
STATE_ABBREV = db_sts.STATE_ABBREV
STATE_NM = db_sts.STATE_NM

A_GOOD_STATE = 'AL'


class State():
    def __init__(self, abbrev: str, name: str):
        """
        """
        self.flds = {}
        self.flds[STATE_ABBREV] = abbrev
        self.flds[STATE_NM] = name

    def get_id(self):
        return self.flds[STATE_ABBREV]

    def get_descr(self):
        return self.flds[STATE_NM]

    def to_json(self):
        return tjs.to_json(self)

    def get_dict(self):
        return self.flds

    def __getitem__(self, key):
        # to help return list of dict cats:
        return self.flds[key]
