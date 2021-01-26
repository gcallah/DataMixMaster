import pytest

from aql.aql_obj import (
    AQLProg, APISec, JoinSec, TransInstSec, TargetSec, ColSec
)
from aql.parse import Parser
from exceptions.exceptions import BadQueryError


def test_empty_query():
    """
    If the submitted query is empty, we should throw an exception.
    """
    query = ""

    with pytest.raises(BadQueryError):
        Parser(query).parse()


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

    with pytest.raises(BadQueryError):
        Parser(query).parse()


def test_parse_single_API_call():
    query = """
    consts:
      &NO_CHANGE null
    
    APIs:
      "0": *NO_CHANGE
    """

    aql = Parser(query).parse()

    assert aql == AQLProg(
        sources=[APISec("0", ColSec())],
        join=JoinSec()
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

    aql = Parser(query).parse()

    assert aql == AQLProg(
        sources=[APISec("0",
                        ColSec(tis=[TransInstSec(names=['col_1', 'col_2']),
                                    TransInstSec(names=['col_1', 'col_3'])]))
                 ],
        join=JoinSec()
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

    aql = Parser(query).parse()

    assert aql == AQLProg(
        sources=[APISec("0",
                        ColSec(tis=[TransInstSec(names=['col_1', 'col_2'],
                                                 type_='int64')]))
                 ],
        join=JoinSec()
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

    aql = Parser(query).parse()

    assert aql == AQLProg(
        sources=[APISec("0",
                        ColSec(tis=[
                            TransInstSec(names=['col_1', 'col_2'],
                                         rename_={'col_1': 'new_name_1',
                                                  'col_2': 'new_name_2'})]))
                 ],
        join=JoinSec()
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
    parser = Parser(query)
    parser.parse()
    assert parser.context['target'] == TargetSec(freq='1D')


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

    aql = Parser(query).parse()

    assert aql == AQLProg(
        sources=[APISec("0",
                        ColSec(tis=[TransInstSec(names=['col_1'],
                                                 func='sum',
                                                 target=TargetSec(freq='1D'))
                                    ]))],
        join=JoinSec()
    )
