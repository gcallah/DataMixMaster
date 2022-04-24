
"""
The parent of all CSV data sources.
"""

import datasource.data_source as dsrc
import datasource.primary_key as pk

HDR_LINE_NO = 'header_line_no'


class CsvSource(dsrc.DataSource):
    def __init__(self, name, cat_code, stype, header_line_no=1,
                 key_type=pk.BY_COL_NM, **kwargs):
        """
        Initialize a CSV data source.
        `header_line_no` is where the column headers appear.
        Some data sources have them on line 2 or 3!
        `key_type` is how we find the primary key.
        """
        super().__init__(name, cat_code, stype, **kwargs)
        self.flds[dsrc.FORMAT] = dsrc.CSV
        self.flds[HDR_LINE_NO] = header_line_no
        self.flds[dsrc.KEY_TYPE] = key_type

    def populate(self):
        self.data = 'make this class concrete'
