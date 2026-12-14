"""
Our interface to a collection of data.
"""
from copy import deepcopy
from functools import wraps

import backendcore.data.db_connect as dbc

from backendcore.data.caching import DataCollection
from backendcore.data.query import list_to_dict_multi_key

from backendcore.common.constants import (
    CODE,
    NAME,
)


class MultiKeyCollection(DataCollection):
    """
    DataCollection subclass that has multiple key fields.
    """

    SECONDARY_POS = 1

    def __init__(self, db_nm: str, collect_nm: str, key_fld: str = CODE,
                 secondary_key_fld: str = NAME, sort_fld: str = NAME,
                 sort_order=dbc.ASC, no_id=True):
        super().__init__(db_nm, collect_nm, key_fld=key_fld,
                         sort_fld=sort_fld, sort_order=sort_order, no_id=no_id)
        self.secondary_key_fld = secondary_key_fld
        self.flds_key = str(key_fld) + str(secondary_key_fld)

    def fetch_dict(self, filters=None):
        rec_list = self.fetch_list(filters)
        return deepcopy(list_to_dict_multi_key(self.key_fld,
                                               self.secondary_key_fld,
                                               rec_list))

    def fetch_json(self, filters=None):
        rec_list = self.fetch_list(filters)
        return deepcopy(list_to_dict_multi_key(self.key_fld,
                                               self.secondary_key_fld,
                                               rec_list,
                                               stringify=True))

    def fetch_by_primary_key(self, key_val):
        rec_dict = self.fetch_dict()
        this_key_results = {}
        for key in rec_dict:
            if rec_dict[key][self.key_fld] == key_val:
                secondary_key_val = key[self.SECONDARY_POS]
                this_key_results[secondary_key_val] = rec_dict[key]
        return this_key_results

    def fetch_by_key(self, primary_key_val, secondary_key_val):
        recs = self.fetch_dict()
        return recs.get((primary_key_val, secondary_key_val))

    def exists(self, primary_key_val: str, secondary_key_val: str):
        """
        Is a record with this code already in the factor DB?
        Returns True if so, else False.
        """
        return self.fetch_by_key(primary_key_val,
                                 secondary_key_val) is not None

    def add(self, rec: dict, clear_cache=True):
        """
        Creates a new record.
        If a record already has the given key_val, raise ValueError.
        By default we just clear the cache but if it is large we might not
        want to do that.
        """
        primary_key_val = rec.get(self.key_fld, None)
        print(f'{primary_key_val=}')
        secondary_key_val = rec.get(self.secondary_key_fld, None)
        print(f'{secondary_key_val=}')
        if self.exists(primary_key_val, secondary_key_val):
            print('key exists')
            raise ValueError(f'Attempt to add an existing {primary_key_val=},'
                             f' {secondary_key_val=}')
        ret = dbc.create(self.db_nm, self.collect_nm, rec)
        print(f'Inserted record: {ret=}')
        if clear_cache:
            self.clear_cache()
        return ret

    def delete(self, primary_key_val, secondary_key_val, by_id: bool = False):
        """
        Deletes a record by key_val.
        If the key_val doesn't exist raises ValueError.
        Otherwise, return the DB result of the delete.
        """
        if not self.exists(primary_key_val, secondary_key_val):
            raise ValueError(f'Attempt to delete a non-existent'
                             f' {primary_key_val=}, {secondary_key_val=}.')
        if by_id:
            ret = dbc.delete_by_id(self.db_nm, self.collect_nm,
                                   primary_key_val)
        else:
            ret = dbc.delete(self.db_nm,
                             self.collect_nm,
                             {self.key_fld: primary_key_val,
                              self.secondary_key_fld: secondary_key_val})
        self.clear_cache()
        return ret


def needs_multikey_cache(fn, cache_nm, db_nm, collect_nm, key_fld=CODE,
                         secondary_key_fld: str = NAME, sort_fld=NAME,
                         no_id=True):
    """
    Should be used to decorate any function that uses MultiKeyCollection
    methods.
    """
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if not MultiKeyCollection.is_registered(cache_nm):
            MultiKeyCollection(db_nm,
                               collect_nm,
                               key_fld=key_fld,
                               secondary_key_fld=secondary_key_fld,
                               sort_fld=sort_fld,
                               no_id=no_id)
        return fn(*args, **kwargs)
    return wrapper
