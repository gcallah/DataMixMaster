"""
Handle the before queries section of an AQL program.
"""
import common.time_fmts as tfmt
import datasource.freq as frq

import aql.aql_entities as aent

BEFORE_QUERIES = 'before-queries'
FREQ = aent.FREQ
VALID_FREQ = frq.ANNUALLY
ORIGIN = aent.ORIGIN


"""
Before query parameters:
"""


class Origin(aent.AQLField):
    """
    Holds the DataSet's desired... date orientation? The idea is that we might
    one day be able to use 'Monday' or 'Friday' as an origin value.
    """
    def __init__(self, date):
        if not tfmt.is_valid_date(date):
            raise ValueError(f'Invalid {date=} in Origin constructor.')
        super().__init__(ORIGIN, date)


class Freq(aent.AQLField):
    """
    Holds the DataSet's desired date frequency.
    Fill in a default if nothing passed.
    """
    def __init__(self, freq):
        if freq is None:
            freq = frq.DEF_FREQ
        if not frq.is_valid_freq(freq):
            raise ValueError(f'Invalid {freq=} in Freq constructor.')
        super().__init__(FREQ, freq)


def parse_origin(origin: str) -> Origin:
    return Origin(origin)


def parse_freq(freq: str) -> Freq:
    return Freq(freq)


# modify the following if we add more!
RPT_PARAMS = {
    FREQ: parse_freq,
    ORIGIN: parse_origin
}
VALID_RPT_PARAM = FREQ  # for testing


def parse_rpt_param(name: str, rpt_param) -> aent.AQLField:
    """
    A rpt_param is a string name and its associated value.
    """
    if name not in RPT_PARAMS:
        raise ValueError(f"Unknown rpt_param name: {name}")
    return RPT_PARAMS[name](rpt_param)


# modify the following if we add more!
ALL_BEFORE_QUERIES = {FREQ: VALID_FREQ, ORIGIN: '2020-02-01'}


class BeforeQueries(aent.AQLDict):
    def __init__(self, components):
        for comp in components:
            if comp not in RPT_PARAMS:
                raise ValueError(f'Invalid comp for BeforeQueries: {comp=}')
        super().__init__(BEFORE_QUERIES, components)


def parse_before_queries(section: dict) -> aent.AQLDict:
    """
    The before-queries section consists of either
        (1) Nothing
        or
        (2) One or more of:
            RptParamName: RptParamBody
    """
    if not section:
        return BeforeQueries({})
    before_queries = dict()
    for nm, rpt_param in section.items():
        before_queries[nm] = parse_rpt_param(nm, rpt_param)
    return BeforeQueries(before_queries)


def create_empty_before_queries():
    """
    To be used in creating empty parse tree.
    """
    return BeforeQueries({})
