"""
Base class for data that comes from URLs.
"""
import validators

import data.apis as apis
import datasource.data_source as dsrc

URL = apis.URL
CITE = apis.CITE


class UrlSource(dsrc.DataSource):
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

    def to_json(self):
        jrep = super().to_json()
        jrep[URL] = self.url
        return jrep


class TestUrlSource(UrlSource):
    """
    Let's provide tests a way to test this abstract class with a concrete
    instance.
    We need to override the abstract method populate() in order
    to instantiate a test object that can be used to test the abstract
    class.
    When further abstract methods are added in the future, we must
    provide concrete instantiations of them here!
    """
    def __init__(self, name, cat_code, stype, url, cols={}):
        super().__init__(name, cat_code, stype, url, cols=cols)

    def populate(self):
        self.data = 'Just something to put here!'
