"""
This is our class that describes NCEI's data sources.
"""
from random import randint
from copy import deepcopy

import backendcore.data.form_filler as ff

from common.api_consts import CREATOR, URL
from common.api_consts import CITE
import datasource.data_source as dsrc
import datasource.sources.csv_source as csvsrc
import datasource.sources.csv_url as cusrc

# A bunch o' constants for the National Center for Environmental Information:
NCEI = 'NCEI'
BIG_NUM = 1000000000000

CITE_DEFAULT = 'National Centers for Environmental Information'

PK_NM = csvsrc.PK_NM
PK_FMT = csvsrc.PK_FMT
VALUE_COL = 'Value'
RENAME = 'rename'
RENAME_QSTN = f'If this data contains a col named {VALUE_COL}, '
RENAME_QSTN += 'what should we rename it? (leave blank if no '
RENAME_QSTN += f'col named {VALUE_COL}!)'


class NceiSource(cusrc.CsvUrlSource):
    """
    Used for data from the National Center for Env. Info.
    """
    def _gen_id(self):
        return NCEI + str(randint(0, BIG_NUM) + BIG_NUM)

    def __init__(self, flds):
        super().__init__(flds)


bad_ncei_json = dsrc.GOOD_DSRC_JSON.copy()
bad_ncei_json[CREATOR] = NCEI


def get_good_json():
    good_json = deepcopy(bad_ncei_json)
    # to be good, bad needs to add:
    good_json[URL] = 'https://some.fake.url/'
    good_json[PK_NM] = 'Year'
    good_json[PK_FMT] = '%Y'
    return good_json


NCEI_FORM = deepcopy(cusrc.CSVURL_FORM)
for fld in NCEI_FORM:
    if fld[ff.FLD_NM] == CITE:
        fld[ff.DEFAULT] = CITE_DEFAULT
        break


def get_form_flds() -> list:
    return NCEI_FORM


def main():
    new_nsrc = NceiSource(get_good_json())
    print(new_nsrc)


if __name__ == "__main__":
    main()
