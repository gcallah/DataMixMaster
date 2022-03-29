
"""
The parent of all CSV data sources.
"""

import datasource.data_source as dsrc


class CsvSource(dsrc.DataSource):
    def __init__(self, name, cat_code, stype, header_line_no=1,
                 **kwargs):
        super().__init__(name, cat_code, stype, **kwargs)
        self.format = dsrc.CSV
