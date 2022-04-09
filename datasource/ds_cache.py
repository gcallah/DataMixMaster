
"""
This module provides caching for all data sources.
"""

import datasource.data_source as dsrc


class DSCache():
    def __init__(self):
        self.sources = {}

    def __len__(self):
        return len(self.sources)

    def insert(self, src):
        if not isinstance(src, dsrc.DataSource):
            raise TypeError('Invalid type for a data source cache: '
                            + f'{type(src)=}')
        else:
            self.sources[src.get_id()] = src

    def __contains__(self, src_id):
        return src_id in self.sources

    def remove(self, src_id):
        del self.sources[src_id]

    def clear(self):
        return self.sources.clear()

    def get_src(self, src_id):
        return self.sources.get(src_id, None)
