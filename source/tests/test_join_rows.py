"""
Tests join_rows.py
"""
import pandas as pd

from source.data_set import DataSet, Col
from source.join_rows import perform_row_joins
from aql.spec import assemble_spec


def test_row_join():
    spec = assemble_spec(spec_str="""
    consts:
      &NO_CHANGE null

    "APIs":
      "0": *NO_CHANGE
      "1": *NO_CHANGE

    row_joins:
      - ["0", "1"]
    """)

    ds1 = DataSet(
        name="ds1",
        descr="first ds",
        tag="0",
        cols=[Col(name='a'), Col(name='b')],
        df=pd.DataFrame(
            columns=['a', 'b'],
            data=[[1, 2], [3, 4]]
        )
    )
    ds2 = DataSet(
        name="ds2",
        descr="second ds",
        tag="1",
        cols=[Col(name='a'), Col(name='b')],
        df=pd.DataFrame(
            columns=['a', 'b'],
            data=[[5, 6], [7, 8]]
        )
    )

    dss = perform_row_joins([ds1, ds2], spec)

    correct_ds = DataSet(
        name="ds1 + ds2",
        descr="first ds + second ds",
        cols=[Col(name='a'), Col(name='b')],
        df=pd.DataFrame(
            columns=['a', 'b'],
            data=[[1, 2], [3, 4], [5, 6], [7, 8]]
        )
    )

    assert dss == [correct_ds]
