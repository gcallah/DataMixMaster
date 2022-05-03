
"""
The parent of all JSON data sources.
"""

import datasource.data_source as dsrc


class JsonSource(dsrc.DataSource):
    def __init__(self, flds):
        super().__init__(flds)
        self.flds[dsrc.FORMAT] = dsrc.JSON  # must be!

    def populate(self):
        self.data = 'make this class concrete'
