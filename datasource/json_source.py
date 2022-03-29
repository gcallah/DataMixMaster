
"""
The parent of all JSON data sources.
"""

import datasource.data_source as dsrc


class JsonSource(dsrc.DataSource):
    def __init__(self, name, cat_code, stype, **kwargs):
        super().__init__(name, cat_code, stype, fmt=dsrc.JSON,
                         **kwargs)

    def populate(self):
        self.data = 'make this class concrete'
