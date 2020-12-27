import pandas as pd
from unittest.mock import patch

from source.constants import TIME_SERIES
from source.data_set import DataSet, Col
from source.fetch import fetch
from source.spec import assemble_spec


@patch("source.data_set.DataSet.from_api_call")
def test_resample_one_select_another(from_api_call):
    """
    Test case where we change the frequency of one DataSet and merely select
    the columns of another.
    """
    cols1 = [Col(name='a', type_='Int64'),
             Col(name='z', type_='float64')]

    df1 = pd.DataFrame(columns=['a'],
                       data=range(14),
                       index=pd.date_range('2020-01-01',
                                           periods=14,
                                           freq='1D'))
    df1.index.name = 'date'

    cols2 = [Col(name='b', type_='Int64'),
             Col(name='c', type_='Int64')]
    df2 = pd.DataFrame(columns=['b', 'c'],
                       data=[[1, 2],
                             [3, 4]],
                       index=pd.date_range('2020-01-01',
                                           periods=2,
                                           freq='7D'))
    df2.index.name = 'date'

    # first call to DataSet.from_api_call will result in the first element of
    # this array. The second call will result in the second DataSet.
    from_api_call.side_effect = [
        DataSet(name="hello",
                descr="descr",
                dtype=TIME_SERIES,
                stype='1D',
                cols=cols1,
                df=df1),

        DataSet(name="world",
                descr="descr",
                dtype=TIME_SERIES,
                stype='7D',
                cols=cols2,
                df=df2
                )
    ]

    spec_str = """
    consts:
      &NO_CHANGE null

    freq: 7D

    APIs:
      - "37":
          cols:
            - names: [a]
              type: Int64
              func: sum
      - "38":
          cols:
            - names: [b]
              type: Int64
              func: *NO_CHANGE
    """

    cor_cols = [Col(name='a', type_="Int64"), Col(name='b', type_="Int64")]
    cor_df = pd.DataFrame(columns=['a', 'b'],
                          data=[[21, 1],
                                [70, 3]],
                          index=pd.date_range('2020-01-01',
                                              periods=2,
                                              freq='7D')).astype('Int64')

    cor_df.index.name = 'date'
    exp_ds = DataSet(
        name="hello + world",
        descr="descr + descr",
        dtype=TIME_SERIES,
        stype='7D',
        cols=cor_cols,
        df=cor_df
    )

    act_ds = fetch(assemble_spec(spec_str=spec_str))

    assert exp_ds == act_ds
