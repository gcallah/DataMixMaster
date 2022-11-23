"""
This module deals with collections of columns.
"""

import datasource.col as col
import datasource.primary_key as pk


class ColSet():
    """
    Provide methods for dealing with collections of cols.
    This was a list before this class was created, so we
    provide dunder list methods for backwards compatibility.
    All the type checks should be gradually eliminated as we
    cutover to using ColSet methods.
    """
    def __init__(self, cols=None):
        self.cols = []
        if cols is not None:
            for colmn in cols:
                if isinstance(colmn, col.Col):
                    self.cols.append(colmn)
                else:
                    raise TypeError(self._bad_col_msg(colmn))

    def _bad_col_msg(self, colmn):
        return f'Attempt to add {type(colmn)=} to ColSet.'

    # Here begin dunder methods:
    def __eq__(self, other):
        return self.cols == other.cols

    def __str__(self):
        return str(self.cols)

    def __repr(self):
        return repr(self.cols)

    def __iter__(self):
        return iter(self.cols)

    def __len__(self):
        return len(self.cols)

    def __contains__(self, col_sought):
        return col_sought in self.cols

    def __add__(self, other):
        if isinstance(other, ColSet):
            return ColSet(self.cols + other.cols)
        elif isinstance(other, list):
            return ColSet(self.cols + other)
        else:
            raise TypeError(f'Adding bad type to ColSet: {type(other)=}')

    def __getitem__(self, index):
        return self.cols[index]

    # Now here are the methods we really want outsiders to use:
    def copy(self):
        return ColSet(cols=[colmn.copy() for colmn in self.cols])

    def retype_col(self, new_type, dframe, col_nm=None):
        """
        Unfortunately, at present we need to pass down a dframe from
        above to make this work!
        We often have single col ColSets... then `col_nm` is not needed.
        """
        colmn = None
        if col_nm:
            colmn = self.get_col_by_nm(col_nm)
        elif len(self.cols) > 0:
            colmn = self.cols[0]
        if colmn:
            colmn.retype(new_type, dframe)

    def add_col(self, new_col):
        if isinstance(new_col, col.Col):
            self.cols.append(new_col)
        else:
            raise TypeError(self._bad_col_msg(new_col))

    def get_col_by_nm(self, col_nm):
        for colmn in self.cols:
            if col_nm == colmn.get_name():
                return colmn
        return None

    def get_col_name(self, idx):
        return self.cols[idx].get_name()

    def get_col_names(self):
        col_nms = []
        for colmn in self.cols:
            col_nms.append(colmn.get_name())
        return col_nms

    def to_json(self, sort=False, freq=None):
        json_ret = []
        for colmn in self.cols:
            json_ret.append(colmn.to_json())
        if sort:
            name = pk.get_default_pk_nm(freq=freq)
            index_col = col.Col(name=name).to_json()
            json_ret = [index_col] + json_ret
        return json_ret
