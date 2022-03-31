"""
Base class for data that comes from URLs.
"""
import validators

import common.form_filler as ff
import data.cats as cats
import datasource.domain as dom
import datasource.stype as styp
from datasource.data_source import NAME, CAT_CODE, STYPE, DOM_DEFAULT
from datasource.data_source import DESCR, DOMAIN, AUTH_KEY

API_KEY_FLD = 'api_key'
URL = 'url'

URL_COMMON_FLDS = [
    {
        ff.FLD_NM: AUTH_KEY,
        ff.QSTN: 'Enter your authorization key:',
    },
    {
        ff.FLD_NM: NAME,
        ff.QSTN: 'What is the name of this API?'
    },
    {
        ff.FLD_NM: CAT_CODE,
        ff.QSTN: 'What category does this fall under?',
        ff.CHOICES: cats.fetch_cats()
    },
    {
        ff.FLD_NM: STYPE,
        ff.QSTN: 'What is its time period?',
        ff.CHOICES: styp.get_valid_stypes()
    },
    {
        ff.FLD_NM: DOMAIN,
        ff.QSTN: 'Enter a domain:',
        ff.CHOICES: dom.get_valid_domains(),
        ff.DEFAULT: DOM_DEFAULT,
    },
    {
        ff.FLD_NM: DESCR,
        ff.QSTN: 'Do you want to provide more description?',
        ff.OPT: True,
    },
]


class UrlSource():
    """
    url -- duh! NOT an optional parameter for a URLSource.
    """
    def __init__(self, url, **kwargs):
        if not validators.url(url):
            raise ValueError(f'Invalid URL: {url=}')
        self.url = url
