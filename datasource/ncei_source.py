"""
This is our class that describes NCEI's data sources.
"""
from random import randint

import common.form_filler as ff
import datasource.primary_key as pk
import datasource.data_source as dsrc
import datasource.csv_source as csvsrc
import datasource.url_source as usrc
from datasource.data_source import CREATOR, URL, APISUBSET
from datasource.data_source import API_ID, KEY_TYPE, CITE

# A bunch o' constants for the National Center for Environmental Information:
NCEI = 'NCEI'
BIG_NUM = 1000000000000

CITE_DEFAULT = 'National Centers for Environmental Information'

BY_COL_NM = pk.BY_COL_NM
PK_NM = 'pk_nm'
PK_FMT = 'pk_fmt'
VALUE_COL = 'Value'
RENAME = 'rename'
RENAME_QSTN = f'If this data contains a col named {VALUE_COL}, '
RENAME_QSTN += 'what should we rename it? (leave blank if no '
RENAME_QSTN += f'col named {VALUE_COL}!)'


class NceiSource(csvsrc.CsvSource, usrc.UrlSource):
    """
    Used for data from the National Center for Env. Info.
    Missing `PK_NM` or `PK_FMT` will raise key error.
    """
    def _gen_id(self):
        return NCEI_ABBR + str(randint(BIG_NUM) + BIG_NUM)

    def __init__(self, flds):
        super().__init__(flds)
        usrc.UrlSource.__init__(self, url=flds[URL])
        if API_ID not in flds or flds[API_ID] is None:
            self.flds[API_ID] = self._gen_id()
        self.flds[KEY_TYPE] = BY_COL_NM
        self.flds[APISUBSET] = dsrc.DEF_API_SUBSET
        self.flds[PK_NM] = flds[PK_NM]
        self.flds[PK_FMT] = flds[PK_FMT]


good_ncei_json = dsrc.GOOD_DSRC_JSON


NCEI_FORM = (usrc.URL_COMMON_FLDS
             + [
                   {
                       ff.FLD_NM: CREATOR,
                       ff.DEFAULT: NCEI,
                   },
                   {
                       ff.FLD_NM: RENAME,
                       ff.QSTN: RENAME_QSTN,
                       ff.OPT: True,
                   },
                   {
                       ff.FLD_NM: dsrc.URL,
                       ff.QSTN: 'What is the URL of the data?'
                   },
                   {
                       ff.FLD_NM: CITE,
                       ff.QSTN: 'How should we cite this API?',
                       ff.DEFAULT: CITE_DEFAULT,
                   },
                   {
                       ff.FLD_NM: dsrc.HDR_LINE_NO,
                       ff.QSTN: 'On what line are the column names found?',
                       ff.TYPECAST: ff.INT,
                       ff.DEFAULT: 0,
                   },
                   {
                       ff.FLD_NM: PK_NM,
                       ff.QSTN: 'What is the name of the primary key?',
                   },
                   {
                       ff.FLD_NM: PK_FMT,
                       ff.QSTN: 'What is the format of the primary key?',
                   },
               ])


def get_form_flds() -> list:
    return NCEI_FORM


def main():
    # must re-think!
    return 0


if __name__ == "__main__":
    main()
