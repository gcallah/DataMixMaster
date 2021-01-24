from aql.aql_obj import (
    AQLProg, APIStmt, JoinStmt, TIStmt, TargetStmt,
    NO_CHANGE
)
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
        target=_get_target(d),
        sources=_get_sources(d),
        join=JoinStmt()
    )


def _get_target(d: dict):
    return TargetStmt(freq=d.get('freq', NO_CHANGE))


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
        type_=ti.get('type'),
        func=ti.get('func'),
        rename_=ti.get('rename')
    ) for ti in tis]


def _get_join():
    return JoinStmt()