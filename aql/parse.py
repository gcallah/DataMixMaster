from aql.aql_obj import AQLProg, APIStmt, JoinStmt, TIStmt
from aql.spec import load_yaml_string


def parse(query: str) -> AQLProg:
    d = load_yaml_string(query)
    return AQLProg(
        sources=_get_sources(d),
        join=JoinStmt()
    )


def _get_sources(d: dict):
    apis = d.get('APIs')
    # TODO raise exception if no sources

    print(apis.items())

    return [APIStmt(
        api_id=api_id,
        tis=_get_tis(tis))
        for api_id, tis in apis.items()
    ]


def _get_tis(tis):
    if not tis:
        return None

    return [TIStmt(ti.get('names'),
                   ti.get('type')) for ti in tis]
