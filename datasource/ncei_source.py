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
PK_NM = csvsrc.PK_NM
PK_FMT = csvsrc.PK_FMT
VALUE_COL = 'Value'
RENAME = 'rename'
RENAME_QSTN = f'If this data contains a col named {VALUE_COL}, '
RENAME_QSTN += 'what should we rename it? (leave blank if no '
RENAME_QSTN += f'col named {VALUE_COL}!)'

MAND_FLDS = [PK_NM, PK_FMT]


class NceiSource(csvsrc.CsvSource, usrc.UrlSource):
    """
    Used for data from the National Center for Env. Info.
    Missing `PK_NM` or `PK_FMT` will raise key error.
    """
    def _gen_id(self):
        return NCEI + str(randint(0, BIG_NUM) + BIG_NUM)

    def _ncei_defaults(self, flds):
        self.flds[KEY_TYPE] = BY_COL_NM
        self.flds[APISUBSET] = dsrc.DEF_API_SUBSET

    def _ncei_mand_flds(self, flds):
        """
        These HAVE to be passed: KeyError if not.
        """
        self.flds[PK_NM] = flds[PK_NM]
        self.flds[PK_FMT] = flds[PK_FMT]

    def __init__(self, flds):
        super().__init__(flds)
        if URL not in flds:
            raise KeyError('NceiSource must be passed a URL.')
        usrc.UrlSource.__init__(self, url=flds[URL])
        if API_ID not in flds or flds[API_ID] is None:
            self.flds[API_ID] = self._gen_id()
        self._ncei_mand_flds(flds)
        self._ncei_defaults(flds)


bad_ncei_json = dsrc.GOOD_DSRC_JSON.copy()
bad_ncei_json[CREATOR] = NCEI
# to be good, bad would need to add:
good_ncei_json = bad_ncei_json.copy()
good_ncei_json[URL] = 'http://some.fake.url'
good_ncei_json[PK_NM] = 'Year'
good_ncei_json[PK_FMT] = '%Y'


NCEI_FORM = (dsrc.DSRC_COMMON_FLDS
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
    new_nsrc = NceiSource(good_ncei_json)
    print(new_nsrc)


if __name__ == "__main__":
    main()
