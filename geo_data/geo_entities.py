import geo_data.division_query as dvq
import geo_data.region_query as rgq
import geo_data.state_query as stq

import hmda.utils.aggr_flds as agf


def get_all_sub_lvls(level=None, codes=None):
    """
    Finds all sub regions within a certain region. IE: Regions in the country,
    divisions in a region, states in a region.
    """
    if (level == agf.CNTRY):
        return rgq.fetch_codes()
    elif (level == agf.REGION):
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
    agf.REGION: rgq.fetch_codes(),
    agf.DIVISION: dvq.fetch_codes(),
    agf.STATE: stq.fetch_codes(),
}


def get_all_of_lvl(level):
    """
    Returns all possible values for an aggregation level (state, region, etc..)
    """
    return ALL_LEVEL_CODES.get(level)


LEVEL_TO_SUB_CODE = {
    agf.CNTRY: agf.REG_CODE,
    agf.REGION: agf.DIV_CODE,
    agf.DIVISION: agf.ST_CODE,
}


def get_sub_lvl_code(level):
    """
    Returns the sub level (IE an input of division returns states, and an
    input of region returns divisions
    """
    return LEVEL_TO_SUB_CODE.get(level)


LEVEL_TO_CODE = {
    agf.CNTRY: agf.CNTRY,
    agf.REGION: agf.REG_CODE,
    agf.DIVISION: agf.DIV_CODE,
    agf.STATE: agf.ST_CODE,
}


def get_lvl_code(level):
    """
    Returns the sub level (IE an input of division returns states, and an
    input of region returns divisions
    """
    return LEVEL_TO_CODE.get(level)


CODE_TO_LEVEL = {
    agf.CNTRY: agf.CNTRY,
    agf.REG_CODE: agf.REGION,
    agf.DIV_CODE: agf.DIVISION,
    agf.ST_CODE: agf.STATE,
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
