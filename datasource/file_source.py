"""
Base class for data that comes from user's files.
"""
import common.form_filler as ff
import datasource.domain as dom
import datasource.stype as styp
import datasource.data_source as dsrc
import datasource.data_repo as repo


DESCR_LEN = 255


FILESRC_COMMON_FLDS = [
    {
        ff.FLD_NM: dsrc.AUTH_KEY,
        ff.QSTN: 'Enter your authorization key:',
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
]


class FileSource():
    """
    This is a mixin, not in the DataSource hierarchy.
    url -- duh! NOT an optional parameter for a FILESource.
    """
    def __init__(self, url):
        if not validators.url(url):
            raise ValueError(f'Invalid FILE: {url=}')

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
