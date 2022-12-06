
"""
Tests for our data_frame package.
"""

from io import StringIO
from copy import deepcopy
import datetime as dt
import json
import pytest

import numpy as np

import datasource.data_source as dsrc
import datasource.data_frame as dfr
import datasource.date_index as di
import datasource.missing_data as md
import datasource.multi_col_date as mcd
import datasource.primary_key as pk


"""
DataFrame tests.
"""

# these refer to new_dframe_w_nan:
ROWS_WO_NANS = 2
NAN_ROW = 1


@pytest.fixture(scope='function')
def new_dframe_w_nan():
    return dfr.DataFrame(cols=[dfr.TEST_COL_NM],
                         data=[dfr.TEST_DFR_VAL1, np.nan,
                         dfr.TEST_DFR_VAL2],
                         index=deepcopy(di.TEST_DATE_INDEX3))


@pytest.fixture(scope='function')
def new_dframe():
    return dfr.DataFrame(cols=[dfr.TEST_COL_NM],
                         data=[dfr.TEST_DFR_VAL1, dfr.TEST_DFR_VAL2],
                         index=deepcopy(dfr.TEST_DATE_INDEX))


@pytest.fixture(scope='function')
def new_dframe2():
    """
    Just a dupe of the above to test ==
    """
    return dfr.DataFrame(cols=[dfr.TEST_COL_NM],
                         data=[dfr.TEST_DFR_VAL1, dfr.TEST_DFR_VAL2],
                         index=deepcopy(dfr.TEST_DATE_INDEX))


def test_make_test_dframe():
    """
    How to make a test data frame.
    We can repeat the col values!
    """
    res = dfr.make_test_dframe(cols=[dfr.TEST_COL_NM, dfr.TEST_COL_NM2],
                               data=[[dfr.TEST_DFR_VAL1, dfr.TEST_DFR_VAL2],
                                     [dfr.TEST_DFR_VAL1, dfr.TEST_DFR_VAL2]])
    assert isinstance(res, dfr.DataFrame)


def test_data_frame_eq(new_dframe, new_dframe2):
    assert new_dframe == new_dframe2


def test_data_frame_not_eq(new_dframe, new_dframe_w_nan):
    assert not new_dframe == new_dframe_w_nan


def test_clean_csv():
    cleaned_csv = dfr.clean_csv(f'{dfr.CHARS_TO_TRIM} other text')
    assert cleaned_csv == ' other text'


def test_is_valid_close():
    for close in dfr.VALID_CLOSED:
        assert dfr.is_valid_close(close)


def test_is_not_valid_close():
    assert not dfr.is_valid_close('Not a possible close!')


def test_is_valid_orient():
    for orient in dfr.VALID_ORIENTS:
        assert dfr.is_valid_orient(orient)


def test_is_not_valid_orient():
    assert not dfr.is_valid_orient('Not a possible orientation!')


def test_set_get_item(new_dframe):
    new_dframe[dfr.TEST_COL_NM] = dfr.TEST_DSERS
    assert new_dframe[dfr.TEST_COL_NM] == dfr.TEST_DSERS


def test_leave_missing_data(new_dframe_w_nan):
    """
    Leave NaN rows.
    This ought to leave the dframe the same as it was!
    """
    orig_state = deepcopy(new_dframe_w_nan)
    new_dframe_w_nan.fill_missing_data(md.LEAVE)
    assert new_dframe_w_nan == orig_state


def test_remove_missing_data(new_dframe_w_nan):
    """
    Remove NaN rows.
    """
    new_dframe_w_nan.fill_missing_data(md.REMOVE)
    assert len(new_dframe_w_nan) == ROWS_WO_NANS


def test_fill_missing_data_zero(new_dframe_w_nan):
    """
    Fill NaNs with 0.0.
    """
    new_dframe_w_nan.fill_missing_data(md.ZERO)
    assert new_dframe_w_nan.get_val(dfr.TEST_COL_NM, NAN_ROW) == 0.0


def test_fill_missing_data_prev(new_dframe_w_nan):
    """
    Fill NaNs with previous value.
    """
    new_dframe_w_nan.fill_missing_data(md.PREV)
    new_val = new_dframe_w_nan.get_val(dfr.TEST_COL_NM, NAN_ROW)
    assert new_val == dfr.TEST_DFR_VAL1


def test_fill_missing_data_next(new_dframe_w_nan):
    """
    Fill NaNs with next value.
    """
    new_dframe_w_nan.fill_missing_data(md.NEXT)
    new_val = new_dframe_w_nan.get_val(dfr.TEST_COL_NM, NAN_ROW)
    assert new_val == dfr.TEST_DFR_VAL2


def test_make_col_numeric():
    dfr_w_dot = dfr.DataFrame(cols=['a'],
                              data=['0', '.', '2'],
                              index=di.TEST_DATE_INDEX3)
    dfr_w_dot.make_col_numeric('a')
    print(f"{dfr_w_dot['a'][0]=}")
    assert dfr_w_dot['a'][0] == 0
    print(f'type({dfr_w_dot["a"][1]=})')
    print(f'{dfr_w_dot["a"][1]=}')
    assert np.isnan(dfr_w_dot['a'][1])
    assert dfr_w_dot['a'][2] == 2


def test_bad_set_item(new_dframe):
    with pytest.raises(TypeError):
        new_dframe[dfr.TEST_COL_NM] = 17  # anything but a DataSeries!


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


def test_get_col_index(new_dframe):
    assert new_dframe.get_col_index(dfr.TEST_COL_NM) == 0
    with pytest.raises(KeyError):
        new_dframe.get_col_index('Theres no column with this name.')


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


def test_add_cols(new_dframe):
    pd_df = deepcopy(dfr.TEST_PD_DF)
    dfr.add_cols({'new_col': 'new_val'}, pd_df)
    assert 'new_col' in pd_df


def test_create_prim_key(new_dframe):
    """
    Make sure that after we make the primary key, we have a DatetimeIndex.
    """
    new_dframe.create_prim_key(dsrc.GOOD_DSRC_JSON)
    assert new_dframe.is_index_datetime()


def test_multi_col_date_key():
    cols = [mcd.TEST_YR_COL_NM, mcd.TEST_MON_COL_NM, mcd.TEST_DAY_COL_NM,
            dfr.TEST_COL_NM]
    data = [['2020', '01', '01', 47],
            ['21', '1', '1', 49]]
    mcd_dframe = dfr.make_test_dframe(cols, data)
    mcd_dframe.multi_col_date_key(mcd.GOOD_MULTI_COL_DATE_JSON)
    assert mcd_dframe.is_date_in_index('2020-01-01')
    assert mcd_dframe.is_date_in_index('2021-01-01')


def test_merge_dframes():
    this_df1 = deepcopy(dfr.TEST_DFR)
    this_df2 = deepcopy(dfr.TEST_DFR)
    res_df = dfr.merge_dframes(this_df1, this_df2, pk.DEF_PK_NM)
    assert isinstance(res_df, dfr.DataFrame)


def test_calc_stats(new_dframe):
    stats = new_dframe.calc_stats()
    assert isinstance(stats, str)
    assert dfr.STATS_SEP in stats


"""
For the next three tests, if there is no column name
there will be no tab, so we can't look for that.
"""
def test_calc_var(new_dframe):
    var = new_dframe.calc_var()
    assert isinstance(var, str)


def test_calc_skew(new_dframe):
    skew = new_dframe.calc_skew()
    assert isinstance(skew, str)


def test_calc_kurt(new_dframe):
    kurt = new_dframe.calc_kurt()
    assert isinstance(kurt, str)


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
