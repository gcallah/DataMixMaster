from aql.obj.post_join import AQLTitle, AQLStart, AQLFilter, AQLPostJoin
from aql.obj.base import AQLDict
from aql.constants import TITLE, POST_JOIN, START, FILTER
from exceptions.exceptions import BadQueryError

"""
Module for parsing the post-join section of an AQL query.
"""


def parse_title(instr: str) -> AQLTitle:
    """
    The title instr is a string.
    """
    return AQLTitle(instr)


def parse_start(instr: str) -> AQLStart:
    """
    The start instr is a string.
    """
    return AQLStart(instr)


def parse_filter(instr: str) -> AQLFilter:
    """
    The filter instr is a string.
    """
    return AQLFilter(instr)


POST_JOIN_INSTR = {
    TITLE: parse_title,
    START: parse_start,
    FILTER: parse_filter
}


def parse_post_join_instr(nm, instr):
    if nm not in POST_JOIN_INSTR:
        raise BadQueryError(f"Unknown post join instr: {nm}")
    print(f"Recognized section {nm}")
    return POST_JOIN_INSTR[nm](instr)


def parse_post_join(section: dict) -> AQLDict:
    print("In parse_join_queries")
    if not section:
        raise BadQueryError(f"Post-join contains no join instr.")
    dct = dict()
    for nm, spec in section.items():
        dct[nm] = parse_post_join_instr(nm, spec)
    return AQLPostJoin(
        POST_JOIN,
        dct=dct
    )
