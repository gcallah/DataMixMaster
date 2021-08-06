import pandas as pd

import source.data_set as ds


def test_no_op():
    """
    Test that we can do nothing to change the DataFrame's primary key.
    We should not be testing DataFrames!
    """
    api = {
        ds.KEY_TYPE: ds.NO_OP,
        ds.DTYPE: None,
        ds.STYPE: None
    }

    df = pd.DataFrame(columns=['a', 'b', 'c'],
                      data=[[1, 2, 3],
                            [4, 5, 6],
                            [7, 8, 9]])

    df = ds.make_pk(api, df)

    correct_df = pd.DataFrame(columns=['a', 'b', 'c'],
                              data=[[1, 2, 3],
                                    [4, 5, 6],
                                    [7, 8, 9]])

    assert df.equals(correct_df)
