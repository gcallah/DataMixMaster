"""
This is our class that describes NCEI's data sources.
"""
from random import randint

import common.form_filler as ff
import datasource.data_source as dsrc
import datasource.file_source as flsrc
import datasource.csv_source as csvsrc

# Constants for importing CSV files.
BIG_NUM = 1000000000000

CITE_DEFAULT = 'User CSV file'
CSVFILE = 'CSVFILE'
CSV_LEN = 10000


class CsvFileSource(csvsrc.CsvSource, flsrc.FileSource):
    """
    Data from a user's own CSV file.
    """
    def _gen_id(self):
        return CSVFILE + str(randint(0, BIG_NUM) + BIG_NUM)

    def _csvfile_defaults(self, flds):
        pass

    def _csvfile_mand_flds(self, flds):
        """
        These HAVE to be passed: KeyError if not.
        """
        self.flds[dsrc.HDR_LINE_NO] = flds[dsrc.HDR_LINE_NO]

    def __init__(self, flds):
        super().__init__(flds)
        self.flds[dsrc.API_ID] = self._gen_id()
        self._csvfile_mand_flds(flds)
        self._csvfile_defaults(flds)


CSVFILE_FORM = (
    flsrc.FILESRC_COMMON_FLDS
    + [
        {ff.FLD_NM: dsrc.CREATOR, ff.DEFAULT: CSVFILE, },
        {ff.FLD_NM: dsrc.HDR_LINE_NO,
         ff.QSTN: 'On what line are the column names found?',
         ff.TYPECAST: ff.INT, ff.DEFAULT: 0, },
        {ff.FLD_NM: dsrc.PK_NM,
         ff.QSTN: 'What is the name of the primary key?', },
        {ff.FLD_NM: dsrc.PK_FMT,
         ff.QSTN: 'What is the format of the primary key?', },
        {ff.FLD_NM: dsrc.DATA,
         ff.QSTN: 'Please paste your CSV file here:', ff.FLD_LEN: CSV_LEN, },
    ]
)


def get_form_flds() -> list:
    return CSVFILE_FORM


GOOD_CSV = ''


def main():
    new_csvsrc = CsvFileSource(GOOD_CSV)
    print(new_csvsrc)


if __name__ == "__main__":
    main()
