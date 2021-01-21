from aql.aql_obj import AQLProg, APIStmt
from aql.parse import parse


def test_parse_single_API_call():
    query = """
    consts:
        &NO_CHANGE null
    
    APIs:
        "0": *NO_CHANGE
    """

    aql = parse(query)

    assert aql == AQLProg(sources=[APIStmt("0")])
