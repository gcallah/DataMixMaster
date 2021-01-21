from aql.aql_obj import AQLProg, APIStmt, JoinStmt
from aql.spec import load_yaml_string


def parse(query: str) -> AQLProg:
    d = load_yaml_string(query)
    apis = [APIStmt(api) for api in d.get('APIs')]
    join = JoinStmt(sources=apis)
    return AQLProg(join)
