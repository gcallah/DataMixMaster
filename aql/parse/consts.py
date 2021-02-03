from aql.aql_obj import AQLDict, AQLObject
from aql.common import CONSTS


def parse_consts(section: None) -> AQLDict:
    """
    The consts section merely defines the NO_CHANGE const. So the section
    is merely a null value.
    """
    return AQLDict(CONSTS, {CONSTS: AQLObject(section)})
