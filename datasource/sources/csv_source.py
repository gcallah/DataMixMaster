
"""
The parent of all CSV data sources.
"""
import backendcore.data.form_filler as ff

from common.api_consts import (
    BY_COL_NM, HDR_LINE_NO, KEY_TYPE, PK_FMT, PK_NM, DATA_COL,
)
import backendcore.common.time_fmts as tfmt

import datasource.data_source as dsrc


class CsvSource(dsrc.DataSource):
    def __init__(self, flds):
        """
        Initialize a CSV data source.
        `header_line_no` is where the column headers appear.
        Some data sources have them on line 2 or 3!
        `key_type` is how we find the primary key.
        """
        super().__init__(flds)
        self.flds[dsrc.FORMAT] = dsrc.CSV  # must be!
        if HDR_LINE_NO in flds:
            # next is kludge cause of FE bug
            flds[HDR_LINE_NO] = int(flds[HDR_LINE_NO])
            if not isinstance(flds[HDR_LINE_NO], int):
                raise TypeError(f'{HDR_LINE_NO} must be an int.')
        else:
            self.flds[HDR_LINE_NO] = 1
        self.flds[KEY_TYPE] = BY_COL_NM


CSV_FORM = (
    dsrc.DSRC_COMMON_FLDS
    + [
        {ff.FLD_NM: HDR_LINE_NO,
         ff.QSTN: 'On what line are the column names found',
         ff.TYPECAST: ff.INT,
         ff.DEFAULT: 1,
         ff.LOW_VAL: 1,
         ff.HI_VAL: 20, },
        {ff.FLD_NM: PK_NM,
         ff.QSTN: 'What is the name of the date column', },
        {ff.FLD_NM: PK_FMT,
         ff.QSTN: 'What is the format of the date column',
         ff.CHOICES: tfmt.get_date_fmt_map()},
        {ff.FLD_NM: DATA_COL,
         ff.QSTN: 'What is the name of the value column', },
    ]
)
