
"""
The parent of all CSV data sources.
"""

import datasource.data_source as dsrc
import datasource.primary_key as pk

HDR_LINE_NO = 'header_line_no'
PK_NM = 'pk_nm'
PK_FMT = 'pk_fmt'


class CsvSource(dsrc.DataSource):
    def __init__(self, flds):
        """
        Initialize a CSV data source.
        `header_line_no` is where the column headers appear.
        Some data sources have them on line 2 or 3!
        `key_type` is how we find the primary key.
        """
        super().__init__(flds)
        self.flds[dsrc.FORMAT] = dsrc.CSV  # must be!
        if HDR_LINE_NO in flds:
            # next is kludge cause of FE bug
            flds[HDR_LINE_NO] = int(flds[HDR_LINE_NO])
            if not isinstance(flds[HDR_LINE_NO], int):
                print(f'in CsvSource about to throw up: {flds[HDR_LINE_NO]=}')
                raise TypeError(f'{HDR_LINE_NO} must be an int.')
        else:
            self.flds[HDR_LINE_NO] = 1
        print('in CsvSource about to do key type')
        if dsrc.KEY_TYPE in flds:
            if not pk.is_valid_key_type(flds[dsrc.KEY_TYPE]):
                raise ValueError(f'Invalid {flds[dsrc.KEY_TYPE]}.')
        else:
            self.flds[dsrc.KEY_TYPE] = pk.BY_COL_NM
