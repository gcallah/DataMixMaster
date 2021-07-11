# Copyright © 2020 API MixMaster LLC. All rights reserved.

import pandas as pd

import source.data_set as ds
from source.constants import TIME_SERIES
from source.key.make import make_pk
from source.key.name import get_common_pk_nm


def test_date_from_datetime():
    """
    Test that index column that comes to us in the format "YYYY-MM-DDTHH:mm:ss"
    will be make into "YYY-MM-DD" if the STYPE is by days.
    """
    api = dict(
        dtype=TIME_SERIES,
        stype="1D",
    )

    df = pd.DataFrame(
        data=[[0, '2020-01-01T00:00:00+00:00'],
              [1, '2020-01-02T00:00:00+00:00'],
              [2, '2020-01-03T00:00:00+00:00']],
        columns=['a', 'datetime']
    )

    df = make_pk(api=api, df=df)

    correct_df = pd.DataFrame(
        index=pd.date_range('2020-01-01', periods=3, freq='1D'),
        data=range(3),
        columns=['a']
    )
    correct_df.index = correct_df.index.rename(
        get_common_pk_nm(api[ds.DTYPE], api[ds.STYPE])
    )

    assert df.equals(correct_df)
