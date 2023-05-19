
"""
base class for objects stored in our data repos.
"""
import common.to_json as tjs


class RepoObj:
    def __init__(self):
        self.flds = {}

    def to_json(self):
        return tjs.to_json(self)

    def get_dict(self):
        return self.flds

    def __getitem__(self, key):
        # to help return list of dict cats:
        return self.flds[key]
