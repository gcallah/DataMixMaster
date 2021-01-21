from aql.aql_obj import AQLProg, APIStmt
from aql.spec import load_yaml_string


def parse(query: str) -> AQLProg:
    d = load_yaml_string(query)
    api_stmts = [APIStmt(api) for api in d.get('APIs')]
    return AQLProg(sources=api_stmts)
