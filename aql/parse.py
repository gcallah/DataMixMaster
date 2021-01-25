from aql.aql_obj import (
    AQLProg, APIStmt, JoinStmt, TIStmt, TargetStmt,
    NO_CHANGE
)
from aql.spec import load_yaml_string
from exceptions.exceptions import BadQueryException


class Parser:
    """
    Class to assist parsing an AQL string into an executable AQL program.

    Attributes
    ----------
    yaml : dict
        The AQL represented as a  Python object.
    context : dict
    """
    def __init__(self, query: str):
        self.yaml = load_yaml_string(query)
        self.context = dict()

    def parse(self) -> AQLProg:
        """
        Parses a AQL query string and returns an executable AQL program.
        """
        if not self.yaml:
            raise BadQueryException("No AQL query to run.")

        self.context['target'] = self._get_target()

        return AQLProg(
            sources=self._get_sources(),
            join=JoinStmt()
        )

    def _get_target(self):
        target = self.yaml.get('target', NO_CHANGE)
        if not target:
            return None

        return TargetStmt(freq=target.get('freq', NO_CHANGE))

    def _get_sources(self):
        apis = self.yaml.get('APIs')

        if not apis:
            raise BadQueryException("No sources given in AQL query.")

        return [APIStmt(
            api_id=api_id,
            tis=self._get_tis(tis))
            for api_id, tis in apis.items()
        ]

    def _get_tis(self, tis):
        if not tis:
            return None

        return [TIStmt(
            names=ti.get('names'),
            type_=ti.get('type'),
            func=ti.get('func'),
            rename_=ti.get('rename'),
            target=self.context['target']
        ) for ti in tis]

    @staticmethod
    def _get_join():
        return JoinStmt()
