"""
This is our class that describes NCEI's data sources.
"""
import random

import common.form_filler as ff
import datasource.primary_key as pk
import datasource.data_source as dsrc
import datasource.csv_source as csvsrc
import datasource.url_source as usrc
from datasource.data_source import NAME, CAT_CODE, STYPE, CREATOR
from datasource.data_source import CITE, DESCR, DOMAIN

# A bunch o' constants for the National Center for Environmental Information:
# This one is for generating unique API IDs:
BIG_NUM = 100000000

NCEI = 'NCEI'

CITE_DEFAULT = 'National Centers for Environmental Information'

KEY_TYPE = pk.BY_COL_NM
PK_NM = 'pk_nm'
PK_FMT = 'pk_fmt'
VALUE_COL = 'Value'
RENAME = 'rename'
RENAME_QSTN = f'If this data contains a col named {VALUE_COL}, '
RENAME_QSTN += 'what should we rename it? (leave blank if no '
RENAME_QSTN += f'col named {VALUE_COL}!)'


def gen_api_id():
    """
    Just getting a nice unique ID starting with NCEI.
    """
    suffix = random.randint(0, BIG_NUM) + BIG_NUM
    return NCEI + str(suffix)


class NceiSource(csvsrc.CsvSource, usrc.UrlSource):
    """
    Used for data from the National Center for Env. Info.
    """
    def __init__(self, name, cat_code, stype, url,  # noqa CFQ002
                 pk_nm, pk_fmt,  # both needed for NCEI
                 domain=dsrc.DOM_DEFAULT, api_id=None,
                 header_line_no=1,
                 **kwargs):
        super().__init__(name, cat_code, stype,
                         header_line_no=header_line_no, **kwargs)
        usrc.UrlSource.__init__(self, url=url, **kwargs)
        if api_id is None:
            self.API_ID = gen_api_id()
        else:
            self.API_ID = api_id
        self.key_type = KEY_TYPE  # must explain!
        self.APIsubset = {'KouKou': 1, 'SFA': 1, 'Africa': 0}
        self.pk_nm = pk_nm
        self.pk_fmt = pk_fmt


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
                       ff.FLD_NM: usrc.URL,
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
                       ff.CHOICES: pk.get_key_type_map(),
                   },
                   {
                       ff.FLD_NM: PK_FMT,
                       ff.QSTN: 'What is the format of the primary key?',
                   },
               ])


def get_form_flds() -> list:
    return NCEI_FORM


def from_dict(flds):
    cols = {}
    if flds[RENAME]:
        cols = {
            VALUE_COL: {
                RENAME: flds[RENAME],
            }
        }
    return NceiSource(flds[NAME],
                      flds[CAT_CODE],
                      flds[STYPE],
                      flds[usrc.URL],
                      cols=cols,
                      domain=flds[DOMAIN],
                      cite=flds[CITE],
                      descr=flds[DESCR],
                      header_line_no=flds[dsrc.HDR_LINE_NO],
                      pk_nm=flds[PK_NM],
                      pk_fmt=flds[PK_FMT],
                      creator=flds[CREATOR])


def main():
    # must re-think!
    return 0


if __name__ == "__main__":
    main()
