import pytest

from aql.aql_obj import (
    AQLProg, APIStmt, JoinStmt, TIStmt, TargetStmt,
    NO_CHANGE
)
from aql.parse import parse
from exceptions.exceptions import BadQueryException


def test_empty_query():
    """
    If the submitted query is empty, we should throw an exception.
    """
    query = ""

    with pytest.raises(BadQueryException):
        parse(query)


def test_no_sources():
    """
    If the submitted query has no data sources, we should throw an exception.
    """
    query = """
    consts:
      &NO_CHANGE null
      
    target:
        freq: '1D'
    """

    with pytest.raises(BadQueryException):
        parse(query)


def test_parse_single_API_call():
    query = """
    consts:
      &NO_CHANGE null
    
    APIs:
      "0": *NO_CHANGE
    """

    aql = parse(query)

    assert aql == AQLProg(
        target=TargetStmt(freq=NO_CHANGE),
        sources=[APIStmt("0")],
        join=JoinStmt()
    )


def test_parse_single_API_select_columns():
    query = """
    consts:
      &NO_CHANGE null
    
    APIs:
      "0":
        - names: [col_1, col_2]
        - names: [col_1, col_3]
    """

    aql = parse(query)

    assert aql == AQLProg(
        target=TargetStmt(NO_CHANGE),
        sources=[APIStmt("0",
                         tis=[TIStmt(names=['col_1', 'col_2']),
                              TIStmt(names=['col_1', 'col_3'])])
                 ],
        join=JoinStmt()
    )


def test_parse_type():
    query = """
    consts:
      &NO_CHANGE null

    APIs:
      "0":
        - names: [col_1, col_2]
          type: int64
    """

    aql = parse(query)

    assert aql == AQLProg(
        target=TargetStmt(freq=NO_CHANGE),
        sources=[APIStmt("0",
                         tis=[TIStmt(names=['col_1', 'col_2'],
                                     type_='int64')])
                 ],
        join=JoinStmt()
    )


def test_parse_rename():
    query = """
    consts:
      &NO_CHANGE null

    APIs:
      "0":
        - names: [col_1, col_2]
          rename:
            col_1: new_name_1
            col_2: new_name_2
    """

    aql = parse(query)

    assert aql == AQLProg(
        target=TargetStmt(freq=NO_CHANGE),
        sources=[APIStmt("0",
                         tis=[TIStmt(names=['col_1', 'col_2'],
                                     rename_={'col_1': 'new_name_1',
                                              'col_2': 'new_name_2'})])
                 ],
        join=JoinStmt()
    )


def test_target():
    query = """
    consts:
      &NO_CHANGE null

    target:
      freq: '1D'

    APIs:
      "0": *NO_CHANGE
    """

    aql = parse(query)

    assert aql == AQLProg(
        target=TargetStmt(freq='1D'),
        sources=[APIStmt("0")],
        join=JoinStmt()
    )


def test_func():
    """
    Test that the resampling func is picked up by the parser.
    """

    query = """
    consts:
      &NO_CHANGE null

    target:
      freq: '1D'

    APIs:
      "0":
        - names: [col_1]
          func: sum
    """

    aql = parse(query)

    assert aql == AQLProg(
        target=TargetStmt(freq='1D'),
        sources=[APIStmt("0",
                         tis=[TIStmt(names=['col_1'],
                                     func='sum')
                              ])],
        join=JoinStmt()
    )
