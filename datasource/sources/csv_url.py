"""
This is our class that describes CSV data loaded from a URL.
"""
from random import randint

import backendcore.data.form_filler as ff

from common.api_consts import CREATOR, URL

import datasource.data_source as dsrc
import datasource.sources.csv_source as csvsrc

BIG_NUM = 1000000000

CSVURL = 'CSVURL'
CSV_LEN = 10000

PK_NM = csvsrc.PK_NM
PK_FMT = csvsrc.PK_FMT


class CsvUrlSource(csvsrc.CsvSource):
    """
    Data from a URL yielding CSV.
    """
    def _gen_id(self):
        return CSVURL + str(randint(0, BIG_NUM) + BIG_NUM)

    def _validate_flds(self, flds):
        super()._validate_flds(flds)
        if dsrc.URL not in flds:
            raise KeyError(f'Missing {dsrc.URL} in CsvUrlSource init.')
        if PK_NM not in flds:
            raise KeyError(f'Missing {csvsrc.PK_NM} in CsvUrlSource init.')
        if PK_FMT not in flds:
            raise KeyError(f'Missing {csvsrc.PK_FMT} in CsvUrlSource init.')

    def __init__(self, flds):
        """
        """
        super().__init__(flds)
        self.flds[dsrc.API_ID] = self._gen_id()


CSVURL_FORM = (
    csvsrc.CSV_FORM
    + [
        {ff.FLD_NM: CREATOR, ff.DEFAULT: CSVURL, },
        {ff.FLD_NM: URL,
         ff.QSTN: 'What is the URL of this data source?', },
    ]
)


def get_form_flds() -> list:
    return CSVURL_FORM


GOOD_CSV = 'Year, Value\n1990, 45.32\n'
GOOD_CSV_JSON = dsrc.GOOD_DSRC_JSON.copy()
GOOD_CSV_JSON[csvsrc.HDR_LINE_NO] = 1
GOOD_CSV_JSON[dsrc.NAME] = 'CSV URL Test'
GOOD_CSV_JSON[dsrc.URL] = 'https://testurl.com'
GOOD_CSV_JSON[csvsrc.PK_NM] = 'Year'
GOOD_CSV_JSON[csvsrc.PK_FMT] = '%Y'


def main():
    new_csvsrc = CsvUrlSource(GOOD_CSV, GOOD_CSV_JSON)
    print(new_csvsrc)


if __name__ == "__main__":
    main()
