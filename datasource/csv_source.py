
"""
The parent of all CSV data sources.
"""

import datasource.data_source as dsrc


class CsvSource(dsrc.DataSource):
    def __init__(self, name, cat_code, stype, header_line_no=1,
                 **kwargs):
        """
        Initialize a CSV data source.
        header_line_no is where the column headers appear.
        Some data sources have them on line 2 or 3!
        """
        super().__init__(name, cat_code, stype, **kwargs)
        self.format = dsrc.CSV
        self.header_line_no = header_line_no

    def populate(self):
        self.data = 'make this class concrete'
