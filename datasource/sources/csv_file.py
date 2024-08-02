"""
This is our class that describes CSV data loaded from a
user supplied file.
"""
from random import randint

import backendcore.data.form_filler as ff
import backendcore.data.to_json as tjs
import backendcore.security.feature_password as ftpw

from common.api_consts import (
    CREATOR, DATA, HDR_LINE_NO, USER
)
from common.constants import SUCCESS

import datasource.data_source as dsrc
import datasource.file_loader as fldr
import datasource.sources.csv_source as csvsrc

# Constants for importing CSV files.
BIG_NUM = 1000000000000

CITE_DEFAULT = 'User CSV file'
CSVFILE = 'CSVFILE'


class CsvFileSource(csvsrc.CsvSource):
    """
    Data from a user's own CSV file.
    """
    def _gen_id(self):
        return CSVFILE + str(randint(0, BIG_NUM) + BIG_NUM)

    def _csvfile_mand_flds(self, flds):
        """
        These HAVE to be passed: KeyError if not.
        """
        self.flds[HDR_LINE_NO] = flds[HDR_LINE_NO]

    def _create_loader(self, flds):
        """
        Load data from a file.
        """
        self.loader = fldr.FileLoader()

    def __init__(self, flds):
        """
        `data` must be present or we raise a KeyError.
        """
        super().__init__(flds)
        self.data = flds[dsrc.DATA]
        self.flds[dsrc.API_ID] = self._gen_id()
        self._csvfile_mand_flds(flds)

    def to_json(self):
        """
        For csv files, the data is an intrinsic part of the source.
        So we need to NOT put it in excludes.
        And 'auth_key' is private.
        """
        return tjs.to_json(self, excludes=[dsrc.PASS_PHRASE, dsrc.OBJ_ID_NM])

    def to_db(self, pass_phrase, user):
        """
        We don't write user data files to our DB.
        All we do here is check their passphrase.
        """
        if ftpw.phrase_ok(type(self).__name__, pass_phrase, user):
            return SUCCESS
        else:
            raise ValueError(dsrc.NO_AUTH_MSG)

    def get_data(self):
        """
        For user uploaded files the data is always there, so just return
        it with no further fuss.
        """
        return self.data

    def populate(self):
        # should be populated always!
        return self.data

    def is_temp_data(self):
        """
        This data is not permanent so treated differently sometimes.
        """
        return True


CSVFILE_FORM = (
    csvsrc.CSV_FORM
    + [
        {ff.FLD_NM: CREATOR, ff.DEFAULT: CSVFILE, },
        {ff.FLD_NM: USER, },
        {ff.FLD_NM: DATA,
         ff.QSTN: 'Please provide your CSV file here',
         ff.INPUT_TYPE: ff.FILE_LOADER},
    ]
)


def get_form_flds() -> list:
    return CSVFILE_FORM


GOOD_CSV = 'Year, Value\n1990, 45.32\n'
GOOD_CSV_JSON = dsrc.GOOD_DSRC_JSON.copy()
GOOD_CSV_JSON[HDR_LINE_NO] = 1
GOOD_CSV_JSON[dsrc.DATA] = GOOD_CSV


def main():
    new_csvsrc = CsvFileSource(GOOD_CSV, GOOD_CSV_JSON)
    print(new_csvsrc)


if __name__ == "__main__":
    main()
