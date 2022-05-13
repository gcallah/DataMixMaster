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
    This has to be cutover to fields method!
    """
    def __init__(self, url):
        if not validators.url(url):
            raise ValueError(f'Invalid URL: {url=}')

    def populate(self):
        """
        This isn't used now, but will be soon!
        """
        req = dsrc.make_data_req(self.to_json())
        if self.flds[dsrc.FORMAT] == dsrc.JSON:
            self.data = req.json()
        else:
            self.data = req.text
        return self.data
