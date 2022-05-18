"""
Base class for data that comes from URLs.
"""
import validators

import common.form_filler as ff
import datasource.domain as dom
import datasource.stype as styp
import datasource.data_source as dsrc
import datasource.data_repo as repo


DESCR_LEN = 255


class UrlLoader():
    """
    A data source will HAVE-A loader: this is one possible loader.
    url -- duh! NOT an optional parameter for a URLSource.
    """
    def __init__(self, url):
        if not validators.url(url):
            raise ValueError(f'Invalid URL: {url=}')

    def load(self):
        """
        This isn't used now, but will be soon!
        """
        req = dsrc.make_data_req(self.to_json())
        if self.flds[dsrc.FORMAT] == dsrc.JSON:
            self.data = req.json()
        else:
            self.data = req.text
        return self.data
