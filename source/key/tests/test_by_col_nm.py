# Copyright © 2020 API MixMaster LLC. All rights reserved.

import pandas as pd

from source.constants import PANDAS_COL_AXIS
from source.key.by_col_nm import pk_by_col_nm


def test_by_col_nm():
    correct_index = pd.Index(
        ['11000', '11001', '11002', '11003', '11004',
         '11005', '11006', '11007', '11008', '11010']
    )

    df = pd.DataFrame({
        'A': pd.Timestamp('20200101'),
        'B': pd.date_range(start='1/1/1992', periods=10, freq='2M'),
        'C': pd.date_range(start='1/1/2020', periods=10, freq='2Y'),
        'D': [i for i in range(0, 20, 2)],
        'E': ['ann', 'brad', 'cloe', 'dan', 'erin',
              'fred', 'gel', 'hermes', 'iseult', 'john'],
        'F': None,
        # The following has a repeated entry. So it cannot be a pk
        'G': ['11000', '11000', '11002', '11003', '11004',
              '11005', '11006', '11007', '11008', '11010'],
        'H': pd.Series(correct_index)
    })

    correct_df = df.copy().set_index(
        correct_index
    ).drop(
        labels=['H'],
        axis=PANDAS_COL_AXIS
    )

    df = pk_by_col_nm('H', df)
    assert df.equals(correct_df)
