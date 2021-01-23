from aql.aql_obj import AQLProg, APIStmt, JoinStmt, TIStmt
from aql.spec import load_yaml_string
from exceptions.exceptions import BadQueryException


def parse(query: str) -> AQLProg:
    """
    Parses a AQL query string and returns an executable AQL program.
    """
    d = load_yaml_string(query)
    if not d:
        raise BadQueryException("No AQL query to run.")

    return AQLProg(
        sources=_get_sources(d),
        join=JoinStmt()
    )


def _get_sources(d: dict):
    apis = d.get('APIs')

    if not apis:
        raise BadQueryException("No sources given in AQL query.")

    return [APIStmt(
        api_id=api_id,
        tis=_get_tis(tis))
        for api_id, tis in apis.items()
    ]


def _get_tis(tis):
    if not tis:
        return None

    return [TIStmt(
        names=ti.get('names'),
        typ=ti.get('type'),
        rename=ti.get('rename')
    ) for ti in tis]
