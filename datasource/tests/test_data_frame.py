
"""
Tests for our data_frame package.
"""

from io import StringIO
from copy import deepcopy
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


"""
DateIndex tests.
"""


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


@pytest.fixture(scope='function')
def new_dframe():
    return dfr.DataFrame(cols=[dfr.TEST_COL_NM],
                         data=[dfr.TEST_DFR_VAL1, dfr.TEST_DFR_VAL2],
                         index=deepcopy(dfr.TEST_DATE_INDEX).get_index())


def test_get_col_names(new_dframe):
    """
    Should return a list of column names.
    """
    assert dfr.TEST_COL_NM in new_dframe.get_col_names()


def test_drop_row(new_dframe):
    """
    Test dropping a row.
    """
    for index, row in new_dframe.iterrows():
        new_dframe.drop_row(index)

    # we ought to have no rows!
    assert len(new_dframe) == 0


def test_data_frame_to_json(new_dframe):
    """
    If the JSON ain't valid, dumps() will throw an exception.
    """
    json_str = json.dumps(new_dframe.to_json())
    assert isinstance(json_str, str)


def test_reverse_rows(new_dframe):
    """
    Test reversing the data frame's rows.
    """
    new_dframe.reverse_rows()
    # the last shall be first!
    assert new_dframe.get_val(dfr.TEST_COL_NM, 0) == dfr.TEST_LAST_VAL


def test_get_val(new_dframe):
    assert new_dframe.get_val(dfr.TEST_COL_NM, 0) == dfr.TEST_DFR_VAL1


def test_data_frame_len(new_dframe):
    assert len(new_dframe) == dfr.TEST_DFR_LEN


def test_data_frame_str(new_dframe):
    assert isinstance(str(new_dframe), str)


def test_data_frame_getitem(new_dframe):
    assert isinstance(new_dframe[dfr.TEST_COL_NM], pd.Series)


def test_add_cols(new_dframe):
    dfr.add_cols({'new_col': 'new_val'}, new_dframe)
    assert 'new_col' in new_dframe


def test_create_prim_key(new_dframe):
    """
    Make sure that after we make the primary key, we have a DatetimeIndex.
    """
    new_dframe.create_prim_key(dsrc.GOOD_DSRC_JSON)
    assert isinstance(new_dframe.get_index(), pd.DatetimeIndex)


def test_merge_dframes():
    this_df1 = deepcopy(dfr.TEST_DFR)
    this_df2 = deepcopy(dfr.TEST_DFR)
    res_df = dfr.merge_dframes(this_df1, this_df2, dtyp.DATE)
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
        {"date": dfr.TEST_START_DATE,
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
