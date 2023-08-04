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
            divs.extend(dvq.fetch_dict(reg))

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
        return False


def get_all_of_lvl(level):
    """
    Returns all possible values for an aggregation level (state, region, etc..)
    """

    if (level == agf.CNTRY):
        return [agf.US]

    if (level == agf.REGION):
        return rgq.fetch_codes()

    elif (level == agf.DIVISION):
        return get_all_sub_lvls(level=agf.REGION)

    else:
        print("Not a valid level. Use either country, region or division")
        return False


def get_sub_lvl_code(level):
    """
    Returns the sub level (IE an input of division returns states, and an
    input of region returns divisions
    """

    if (level == agf.CNTRY):
        return agf.REG_CODE
    elif (level == agf.REGION):
        return agf.DIV_CODE
    elif (level == agf.DIVISION):
        return agf.ST_CODE
    else:
        print("Invalid level")
        return False


def get_lvl_code(level):
    """
    Returns the sub level (IE an input of division returns states, and an
    input of region returns divisions
    """

    if (level == agf.CNTRY):
        return agf.CNTRY
    elif (level == agf.REGION):
        return agf.REG_CODE
    elif (level == agf.DIVISION):
        return agf.DIV_CODE
    elif (level == agf.STATES):
        return agf.ST_CODE
    else:
        print("Invalid level")
        return False
