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
        ff.FLD_NM: dsrc.NAME,
        ff.QSTN: 'What is the name of this data set?',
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
    """
    def __init__(self):
        pass

    def populate(self):
        pass
