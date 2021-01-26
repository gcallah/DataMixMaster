# Copyright © 2021 API MixMaster LLC. All rights reserved.

from aql.aql_obj import (
    AQLProg, APISec, JoinSec, TransInstSec, TargetSec,
    NO_CHANGE, ColSec
)
from aql.spec import load_yaml_string
from exceptions.exceptions import BadQueryError


TARGET = 'target'
FREQ = 'freq'
APIS = 'APIs'
NAMES = 'names'
TYPE = 'type'
FUNC = 'func'
RENAME = 'rename'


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
            raise BadQueryError("No AQL query to run.")
        self.context[TARGET] = self._get_target()
        return AQLProg(
            sources=self._get_sources(),
            join=JoinSec()
        )

    def _get_target(self):
        target = self.yaml.get(TARGET, NO_CHANGE)
        if not target:
            return None
        return TargetSec(freq=target.get(FREQ, NO_CHANGE))

    def _get_sources(self):
        apis = self.yaml.get(APIS)
        if not apis:
            raise BadQueryError("No sources given in AQL query.")
        return [APISec(
            api_id=api_id,
            col_sec=ColSec(tis=self._get_tis(tis)))
            for api_id, tis in apis.items()
        ]

    def _get_tis(self, tis):
        if not tis:
            return None
        return [TransInstSec(
            names=ti.get(NAMES),
            type_=ti.get(TYPE),
            func=ti.get(FUNC),
            rename_=ti.get(RENAME),
            target=self.context[TARGET]
        ) for ti in tis]

    @staticmethod
    def _get_join():
        return JoinSec()
