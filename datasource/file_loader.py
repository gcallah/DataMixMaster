"""
Base class for data that comes from user's files.
"""
import common.form_filler as ff
import datasource.domain as dom
import datasource.stype as styp
import datasource.data_source as dsrc
import datasource.data_repo as repo


DESCR_LEN = 255


FILELDR_COMMON_FLDS = [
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


class FileLoader():
    """
    Data sources from files will HAVE-A FileLoader.
    """
    def __init__(self):
        pass

    def to_json(self):
        """
        There is nothing to json in this puppy!
        """
        return ''

    def populate(self):
        """
        If these aren't populated to start, it remains to be seen what to do to
        populate them later. So for now: `pass`.
        """
        pass
