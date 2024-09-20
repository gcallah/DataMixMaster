"""
This is the caching for our Risk Span data.
"""
from backendcore.data.caching import (
    DataCollection,
)

DB = 'sfaDB'


class RiskSpanCollection(DataCollection):
    def __init__(self, collect, key_fld, sort_fld):
        super().__init__(DB, collect, key_fld=key_fld,
                         sort_fld=sort_fld, no_id=False)

    def _post_fetch(self):
        for row in self.data_list:
            # turn into millions of dollars:
            pass
