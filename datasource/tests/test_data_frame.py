
"""
Tests for our data_frame package.
"""

from io import StringIO
import datetime as dt
# for testing string dates:
from dateutil.parser import parse
import json
import pytest

# the following import must disappear!
import pandas as pd

import datasource.dtype as dtyp
import datasource.data_source as dsrc
import datasource.data_frame as dfr
import datasource.stype as styp

START = dt.datetime(2000, 1, 1)
END = dt.datetime(2022, 1, 1)
BAD_START = dt.datetime(2024, 1, 1)


def test_init_date_range():
    dr = dfr.DateIndex(start=START, end=END, freq=styp.MONTHLY)
    assert isinstance(dr, dfr.DateIndex)


def test_bad_freq_init_date_range():
    with pytest.raises(ValueError):
        dr = dfr.DateIndex(start=START, end=END,
                           freq='A bad stype!')


def test_bad_dates_init_date_range():
    with pytest.raises(ValueError):
        dr = dfr.DateIndex(start=BAD_START, end=END,
                          freq= styp.MONTHLY)

def test_get_str_dates():
    """
    Ensure our get_str_dates() method returns valid dates.
    """
    dr = dfr.DateIndex(start=START, end=END, freq=styp.MONTHLY)
    for sdate in dr.get_str_dates():
        assert isinstance(parse(sdate), dt.datetime)


"""
DataFrame tests.
"""

def test_get_val():
    assert dfr.TEST_DFR.get_val(dfr.TEST_COL_NM, 0) == dfr.TEST_DFR_VAL1


def test_data_frame_len():
    assert len(dfr.TEST_DFR) == dfr.TEST_DFR_LEN


def test_data_frame_str():
    assert isinstance(str(dfr.TEST_DFR), str)


def test_data_frame_getitem():
    assert isinstance(dfr.TEST_DFR[dfr.TEST_COL_NM], pd.Series)


def test_add_cols():
    my_df = dfr.TEST_DFR.copy()
    dfr.add_cols({'new_col': 'new_val'}, my_df)
    assert 'new_col' in my_df


def test_make_pk():
    """
    Make sure that after we make the primary key, we have a DatetimeIndex.
    """
    my_df = dfr.TEST_DF.copy()
    modified_df = dfr.make_pk(dsrc.GOOD_DSRC_JSON, my_df)
    assert isinstance(modified_df.index, pd.DatetimeIndex)


def test_merge_dframes():
    res_df = dfr.merge_dframes(dfr.TEST_DFR, dfr.TEST_DFR, dtyp.DATE)
    assert isinstance(res_df, dfr.DataFrame)


GOOD_CSV = StringIO(
"""
Year, Porgie Tirebiter References
1990, 6
1991, 4
1992, 3
1993, 2
1994, 4
1995, 3
"""
)


def test_from_csv():
    assert isinstance(dfr.DataFrame.from_csv(GOOD_CSV), dfr.DataFrame)


GOOD_JSON = {
    "observations": [
        {"date": "2020-01-01",
         'a': 1,
         'b': 3,
         },
        {"date": "2020-02-01",
         'a': 2,
         'b': 4,
         }
    ]
}


def test_from_json():
    assert isinstance(dfr.DataFrame.from_json(json.dumps(GOOD_JSON),
                                              adj_index=False),
                      dfr.DataFrame)


GOOD_HTML = """
<html>
<body>
    <table>
        <tr>
            <th>
                'Col A'
            </th>
            <th>
                'Col A'
            </th>
        </tr>
        <tr>
            <td>
                12
            </td>
            <td>
                15
            </td>
        </tr>
    </table>
</body>
</html>
"""


def test_from_html():
    assert isinstance(dfr.DataFrame.from_html(GOOD_HTML), dfr.DataFrame)
