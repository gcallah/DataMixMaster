import pandas as pd

from source.constants import DTYPE, STYPE
from source.key.make import KEY_TYPE, make_pk, NO_OP


def test_no_op():
    """
    Test that we can do nothing to change the DataFrame's primary key.
    """
    api = {
        KEY_TYPE: NO_OP,
        DTYPE: None,
        STYPE: None
    }

    df = pd.DataFrame(columns=['a', 'b', 'c'],
                      data=[[1, 2, 3],
                            [4, 5, 6],
                            [7, 8, 9]])

    df = make_pk(api, df)

    correct_df = pd.DataFrame(columns=['a', 'b', 'c'],
                              data=[[1, 2, 3],
                                    [4, 5, 6],
                                    [7, 8, 9]])

    assert df.equals(correct_df)
