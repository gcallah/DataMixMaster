
"""
base class for objects stored in our data repos.
"""
import backendcore.data.to_json as tjs


class RepoObj:
    def __init__(self):
        self.flds = {}

    def to_json(self):
        return tjs.to_json(self)

    def get_dict(self):
        return self.flds

    def __getitem__(self, key):
        return self.flds[key]

    def __str__(self):
        return str(self.flds)
