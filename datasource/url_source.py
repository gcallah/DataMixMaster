"""
Base class for data that comes from URLs.
"""
import validators

import common.form_filler as ff
import datasource.domain as dom
import datasource.stype as styp
import datasource.fetch_from_url as ffu
import datasource.data_source as dsrc
import datasource.data_repo as repo


DESCR_LEN = 255


URL_COMMON_FLDS = [
    {
        ff.FLD_NM: dsrc.AUTH_KEY,
        ff.QSTN: 'Enter your authorization key:',
    },
    {
        ff.FLD_NM: dsrc.NAME,
        ff.QSTN: 'What is the name of this API?'
    },
    {
        ff.FLD_NM: dsrc.CAT_CODE,
        ff.QSTN: 'What category does this fall under?',
        ff.CHOICES: repo.fetch_cats()
    },
    {
        ff.FLD_NM: dsrc.STYPE,
        ff.QSTN: 'What is its time period?',
        ff.CHOICES: styp.get_stype_map()
    },
    {
        ff.FLD_NM: dsrc.DOMAIN,
        ff.QSTN: 'Enter a domain:',
        ff.CHOICES: dom.get_valid_domains(),
        ff.DEFAULT: dsrc.DOM_DEFAULT,
    },
    {
        ff.FLD_NM: dsrc.DESCR,
        ff.QSTN: 'Do you want to provide more description?',
        ff.OPT: True,
        # the length is just guidance to the front end:
        ff.FLD_LEN: DESCR_LEN,
    },
]


class UrlSource():
    """
    This is a mixin, not in the DataSource hierarchy.
    url -- duh! NOT an optional parameter for a URLSource.
    """
    def __init__(self, url, api_id=None, **kwargs):
        if not validators.url(url):
            raise ValueError(f'Invalid URL: {url=}')
        self.url = url
        if api_id:
            self.API_ID = api_id

    def populate(self):
        self.data = ffu.fetch_data(self.API_ID)
