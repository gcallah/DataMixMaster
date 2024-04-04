"""
Our interface to a collection of data.
"""
from copy import deepcopy

import backendcore.data.db_connect as dbc

from common.constants import (
    CODE,
    NAME,
)

import data.query as qry


class DataCollection(object):
    collections_in_use: dict = {}

    def __init__(self, db_nm: str, collect_nm: str, key_fld: str = CODE,
                 sort_fld: str = NAME, sort_order=dbc.ASC, no_id=True):
        print('Constructing a DataCollection')
        # db_nm might be adjusted when testing.
        if collect_nm in self.collections_in_use:
            raise ValueError('Attempt to instantiate multiple instances of '
                             + f'{collect_nm=}')
        else:
            self.collections_in_use[collect_nm] = 1
        self.db_nm = dbc.setup_connection(db_nm)
        self.collect_nm = collect_nm
        self.key_fld = key_fld
        self.sort_fld = sort_fld
        self.sort_order = sort_order
        self.no_id = no_id
        # our data caches:
        self.data_list = None
        self.data_dict = None

    def __str__(self):
        return str(self.data_list)

    def fetch_list(self):
        if self.data_list is None:
            self.data_list = dbc.fetch_all(self.db_nm,
                                           self.collect_nm,
                                           no_id=self.no_id,
                                           sort=self.sort_order,
                                           sort_fld=self.sort_fld)
        return deepcopy(self.data_list)

    def fetch_dict(self):
        """
        Sometimes it is more convenient to have a dictionary than a list!
        """
        if self.data_dict is None:
            self.data_dict = qry.list_to_dict(self.key_fld,
                                              self.fetch_list())
        return deepcopy(self.data_dict)

    def fetch_by_key(self, key_val: str):
        """
        The key must be unique in our db, so we can fetch a unique
        record based on just it.
        """
        data_dict = self.fetch_dict()
        return data_dict.get(key_val)

    def exists(self, key_val: str):
        """
        Is a record with this code already in the factor DB?
        Returns True if so, else False.
        """
        return self.fetch_by_key(key_val) is not None

    def get_choices(self):
        """
        For pick lists.
        """
        return qry.get_choices(self.fetch_list(), self.key_fld, self.sort_fld)

    def clear_cache(self):
        self.data_list = None
        self.data_dict = None

    def empty_cache(self):  # for testing only!
        print('Hit empty cache')
        self.data_list = []
        self.data_dict = {}

    def add(self, rec: dict):
        """
        Creates a new record.
        If a record already has the given key_val, raise ValueError.
        """
        key_val = rec.get(self.key_fld, None)
        if self.exists(key_val):
            raise ValueError(f'Attempt to add an existing {key_val=}')
        ret = dbc.insert_doc(self.db_nm, self.collect_nm, rec)
        self.clear_cache()
        return ret

    def update(self, key_val: str, update_dict: dict):
        if not self.exists(key_val):
            raise ValueError(f'Attempt to update a non-existent {key_val=}')
        ret = dbc.update_doc(self.db_nm,
                             self.collect_nm,
                             {self.key_fld: key_val},
                             update_dict)
        self.clear_cache()
        return dbc.update_success(ret)

    def update_by_id(self, _id: str, update_dict: dict):
        ret = dbc.update_doc(self.db_nm,
                             self.collect_nm,
                             dbc.create_id_filter(_id),
                             update_dict)
        self.clear_cache()
        return dbc.update_success(ret)

    def delete(self, key_val: str):
        """
        Deletes a record by key_val.
        If the key_val doesn't exist raises ValueError.
        Otherwise, return the DB result of the delete.
        """
        if not self.exists(key_val):
            raise ValueError(f'Attempt to delete a non-existent {key_val=}.')
        ret = dbc.del_one(self.db_nm, self.collect_nm, {self.key_fld: key_val})
        self.clear_cache()
        return ret

    def delete_by_id(self, _id: str):
        """
        Deletes a record by its mongo_id
        """
        ret = dbc.del_by_id(self.db_nm, self.collect_nm, _id)
        self.clear_cache()
        return ret
