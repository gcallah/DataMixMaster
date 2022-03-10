"""
Base class for data that comes from URLs.
"""
import validators

import datasource.data_source as dsrc

URL = 'url'
CITE = 'cite'


class URLSource(dsrc.DataSource):
    """
    New params introduced for a URL source:
        url -- duh! NOT an optional parameter for a URLSource.
        cite -- do we cite someone for the data? (not relevant for local data)
    """
    def __init__(self, name, cat_code, stype, url, **kwargs):
        super().__init__(name, cat_code, stype, **kwargs)
        if not validators.url(url):
            raise ValueError(f'Invalid URL: {url=}')
        self.url = url
        if CITE in kwargs:
            if not isinstance(kwargs[CITE], str):
                raise TypeError(f'Bad type for cite: {type(kwargs[CITE])=}')
            self.cite = kwargs[CITE]
