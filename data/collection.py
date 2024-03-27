"""
Our interface to a collection of data.
"""
from copy import deepcopy

import backendcore.data.db_connect as dbc

from common.constants import (
    CODE,
    NAME,
    # SUCCESS,
)


class DataCollection(object):
    def __init__(self, db_nm: str, collect_nm: str, key_fld_nm: str = CODE,
                 sort_fld: str = NAME, sort_order=dbc.ASC, no_id=True):
        # db_nm might be adjusted when testing.
        self.db_nm = dbc.setup_connection(db_nm)
        self.collect_nm = collect_nm
        self.key_fld_nm = key_fld_nm
        self.sort_fld = sort_fld
        self.sort_order = sort_order
        self.no_id = no_id
        # our data caches:
        self.data_list = None
        self.data_dict = None

    def fetch_list(self):
        if not self.data_list:
            self.data_list = dbc.fetch_all(self.db_nm,
                                           self.collect_nm,
                                           no_id=self.no_id,
                                           sort=self.sort_order,
                                           sort_fld=self.sort_fld)
        return deepcopy(self.data_list)
