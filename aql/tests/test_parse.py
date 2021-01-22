from aql.aql_obj import AQLProg, APIStmt, JoinStmt, TIStmt
from aql.parse import parse


def test_parse_single_API_call():
    query = """
    consts:
      &NO_CHANGE null
    
    APIs:
      "0": *NO_CHANGE
    """

    aql = parse(query)

    assert aql == AQLProg(join=JoinStmt(sources=[APIStmt("0")]))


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
        join=JoinStmt(
            sources=[APIStmt("0",
                             tis=[TIStmt(names=['col_1', 'col_2']),
                                  TIStmt(names=['col_1', 'col_3'])])
                     ]
        )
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
        join=JoinStmt(
            sources=[APIStmt("0",
                             tis=[TIStmt(names=['col_1', 'col_2'],
                                         type_='int64')])
                     ]
        )
    )