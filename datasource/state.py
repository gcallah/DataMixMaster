
"""
A very simple class to describe our states.
"""
import geo_data.state_query as db_sts

from datasource.repo_obj import RepoObj

# constant forwarding:
STATE_CODE = db_sts.STATE_CODE
STATE_NM = db_sts.STATE_NM


class State(RepoObj):
    def __init__(self, abbrev: str, name: str):
        """
        """
        super().__init__()
        self.flds[STATE_CODE] = abbrev
        self.flds[STATE_NM] = name

    def get_id(self):
        return self.flds[STATE_CODE]

    def get_descr(self):
        return self.flds[STATE_NM]
