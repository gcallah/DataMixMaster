"""
This is the caching for our Risk Span data.
"""
from backendcore.data.caching import (
    DataCollection,
)

from sfa.risk_span.common.shared_flds import (
    ORIGINAL_UPB,
    PREVIOUS_BALANCE,
    SCHEDULED_BALANCE,
    UPB,
)

DB = 'sfaDB'

DIV_BY = 1_000_000
DIV_BY_FLDS = [ORIGINAL_UPB, UPB, PREVIOUS_BALANCE, SCHEDULED_BALANCE]


class RiskSpanCollection(DataCollection):
    def __init__(self, collect, key_fld, sort_fld):
        super().__init__(DB, collect, key_fld=key_fld,
                         sort_fld=sort_fld, no_id=False)
        self.post_fetch_called = False  # for testing

    def _post_fetch(self):
        self.post_fetch_called = True  # for testing
        print('in _post_fetch')
        for row in self.data_list:
            for fld in DIV_BY_FLDS:
                if fld in row and isinstance(row[fld], (int, float)):
                    # turn into div_by dollars:
                    row[fld] = row[fld] / DIV_BY
