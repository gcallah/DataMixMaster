"""
This module deals with collections of columns.
"""

import datasource.col as col


class ColSet():
    """
    Provide methods for dealing with collections of cols.
    """
    def __init__(self, cols=None):
        self.cols = []
        for colmn in cols:
            if isinstance(colmn, col.Col):
                self.cols.append(colmn)
            else:
                raise TypeError(f'Attempt to add {type(colmn)=} to ColSet.')

    def add_col(self, new_col):
        if isinstance(new_col, col.Col):
            self.cols.append(new_col)
        else:
            raise TypeError(f'Attempt to add {type(colmn)=} to ColSet.')
