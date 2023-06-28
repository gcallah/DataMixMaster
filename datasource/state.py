
"""
A very simple class to describe our states.
"""
from geo_data.state_query import (
    STATE_CODE,
    STATE_NM,
)

from datasource.repo_obj import RepoObj

TEST_CODE = 'iu'

TEST_STATE_FLDS = {
    STATE_CODE: TEST_CODE,
    STATE_NM: 'IU drip',
}


class State(RepoObj):
    def __init__(self, code: str, doc: dict):
        """
        """
        super().__init__()
        self.flds = doc

    def get_id(self):
        return self.flds[STATE_CODE]

    def get_descr(self):
        return self.flds[STATE_NM]
