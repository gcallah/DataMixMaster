
"""
The parent of all CSV data sources.
"""
import common.form_filler as ff
import common.time_fmts as tfmt

import datasource.data_source as dsrc
import datasource.primary_key as pk

HDR_LINE_NO = 'header_line_no'
PK_NM = pk.PK_NM
PK_FMT = pk.PK_FMT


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
        if dsrc.KEY_TYPE in flds:
            if not pk.is_valid_key_type(flds[dsrc.KEY_TYPE]):
                raise ValueError(f'Invalid {flds[dsrc.KEY_TYPE]}.')
        else:
            self.flds[dsrc.KEY_TYPE] = pk.BY_COL_NM


CSV_FORM = (
    dsrc.DSRC_COMMON_FLDS
    + [
        {ff.FLD_NM: dsrc.HDR_LINE_NO,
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
    ]
)
