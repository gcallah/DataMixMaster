from api_server.consts import (UNCOUNTRY)
from common.api_consts import (STATE_CODE)

import geo_data.division_query as dvq
import geo_data.region_query as rgq
import geo_data.state_query as stq
from geo_data.un_region_consts import UN_REGION
import geo_data.un_region_query as unrq
from geo_data.region_consts import (REGION, REGION_CODE)
import geo_data.un_subregion_query as unsrq
import geo_data.un_subregion_fields as unsrflds
import geo_data.country_query as cntrq

import hmda.utils.aggr_util_flds as agf


def get_all_sub_lvls(level=None, codes=None):
    """
    Finds all sub regions within a certain region. IE: Regions in the country,
    divisions in a region, states in a region.
    """
    if (level == agf.CNTRY):
        return rgq.fetch_codes()
    elif (level == REGION):
        regs = []
        if (codes is None):
            regs = rgq.fetch_dict()
        else:
            regs = codes
        divs = []
        for reg in regs:
            divs.extend(dvq.fetch_by_region(reg))
        return divs
    elif (level == agf.DIVISION):
        divs = []
        if (codes is None):
            divs = dvq.fetch_dict()
        else:
            divs = codes
        states = []
        for div in divs:
            states.extend(stq.fetch_state_codes(div))
        return states
    else:
        print("Invalid level")
        return None


ALL_LEVEL_CODES = {
    agf.CNTRY: [agf.US],
    REGION: rgq.fetch_codes(),
    agf.DIVISION: dvq.fetch_codes(),
    agf.STATE: stq.fetch_codes(),
}


def get_all_of_lvl(level):
    """
    Returns all possible values for an aggregation level (state, region, etc..)
    """
    return ALL_LEVEL_CODES.get(level)


def is_valid_region(reg):
    """
    Determines whether or not the given region code is a valid region
    """
    return (reg is not None and reg in get_all_of_lvl(REGION))


def is_valid_division(div):
    """
    Determines whether or not the given division code is a valid division
    """
    return (div is not None and div in get_all_of_lvl(agf.DIVISION))


def is_valid_state(st):
    """
    Determines whether or not the given state code is a valid state
    """
    return (st is not None and st in get_all_of_lvl(agf.STATE))


LEVEL_TO_SUB_CODE = {
    agf.CNTRY: REGION_CODE,
    REGION: agf.DIV_CODE,
    agf.DIVISION: STATE_CODE,
}


def get_sub_lvl_code(level):
    """
    Returns the sub level (IE an input of division returns states, and an
    input of region returns divisions
    """
    return LEVEL_TO_SUB_CODE.get(level)


LEVEL_TO_CODE = {
    agf.CNTRY: agf.CNTRY,
    REGION: REGION_CODE,
    agf.DIVISION: agf.DIV_CODE,
    agf.STATE: STATE_CODE,
}


def get_lvl_code(level):
    """
    Returns the sub level (IE an input of division returns states, and an
    input of region returns divisions
    """
    return LEVEL_TO_CODE.get(level)


CODE_TO_LEVEL = {
    agf.CNTRY: agf.CNTRY,
    REGION_CODE: REGION,
    agf.DIV_CODE: agf.DIVISION,
    STATE_CODE: agf.STATE,
}


def get_lvl_from_code(code):
    """
    Returns the level type based on the code key
    """
    return CODE_TO_LEVEL.get(code)


def is_valid_code_for_level(level, code):
    """
    Verifies whether or not the given geo_code is a part of the geo level.
    """
    return code in ALL_LEVEL_CODES.get(level)


LVL_TO_SUB_LVL = {
    UN_REGION: unsrflds.UN_SUBREGION,
    unsrflds.UN_SUBREGION: UNCOUNTRY,
}


def get_sub_lvl(level):
    return LVL_TO_SUB_LVL.get(level)


LVL_TO_COLLECT = {
    UN_REGION: unrq.UN_REGION_COLLECT,
    unsrflds.UN_SUBREGION: unsrq.SUB_REG_COLLECT,
    UNCOUNTRY: cntrq.CNTRY_COLLECT,
}


def get_collect_nm(level):
    """
    Returns the collection name for a given level
    """
    return LVL_TO_COLLECT.get(level)


LVL_TO_URL_VAL = {
    unsrflds.UN_SUBREGION: 'UN_SubRegions',
    UNCOUNTRY: 'Countries',
}


def get_url_val(level):
    return LVL_TO_URL_VAL.get(level)


def add_md_link(origin, regs, level):
    sublvl = get_sub_lvl(level)
    sublvl_collect = get_collect_nm(sublvl)
    sublvl_url = get_url_val(sublvl)
    for reg in regs:
        url = f'{origin}/misc/{sublvl_url}/results?{level}={reg}'
        regs[reg][sublvl_collect] = f'[{sublvl_collect}]({url})'
    return regs
