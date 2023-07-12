import data.db_connect as dbc
import geo_data.division_query as dvq
import geo_data.region_query as rgq
import geo_data.state_query as stq

import hmda.aggr_query as agq
import hmda.flds_descrs as fldsd
import hmda.flds_interface as fldsi
import hmda.utils.aggr_flds as agf

FLDS_TO_NA = [fldsd.AVG_LTV, fldsd.MED_LOAN_AMT, fldsd.LIN_MED_DEBT_TO_INC]


def get_all_sub_lvls(level=None, codes=None):
    """
    Finds all sub regions within a certain region. IE: Regions in the country,
    divisions in a region, states in a region.
    """

    if (level == agf.CNTRY):
        return rgq.fetch_region_codes()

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
        return rgq.fetch_region_codes()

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


def create_rollup_aggrs(field=None, level=None):
    '''
    Create national aggregate for bucketed fields.
    If a single field is passed in, only it will be aggregated.
    Additionally, it can take a aggregation level. This level determines what
    region type will have its aggregates calculated. IE a level of Country
    will aggregate based on the values from the regions. A level of region
    will aggregate based on the values from the divisions.
    '''
    years = fldsd.YEARS
    LIMIT = 999999999

    levels = get_all_of_lvl(level)

    for curr_level in levels:
        print('-=-=-=-=-=-=-=--=-=-=-=-')
        print(f'Currently processing {curr_level}')
        for year in years:
            print(f'In year {year}')
            yearly_aggregate = {}
            sub_code = get_sub_lvl_code(level)

            if field is not None:
                projection = {}
                headers = fldsi.get_all_col_hdr(field)
                for header in headers:
                    projection[header] = 1
            else:
                projection = {fldsd.STATE: 0, fldsd.YEAR: 0, sub_code: 0}
                yearly_aggregate = {fldsd.YEAR: year,
                                    get_lvl_code(level): curr_level}

            sub_fields = get_all_sub_lvls(level=level, codes=[curr_level])
            print(f'{sub_code=}')
            print(f'{sub_fields=}')
            filters = {sub_code: {'$in': sub_fields}, fldsd.YEAR: year}
            print(f'{filters=}')

            docs = dbc.select(db_nm=dbc.HMDA_DB,
                              collect_nm=agq.AGGR_COLLECTION,
                              filters=filters,
                              limit=LIMIT,
                              proj=projection,
                              no_id=True)
            for doc in docs:
                for val in doc:
                    if val not in FLDS_TO_NA:
                        if (val in yearly_aggregate):
                            yearly_aggregate[val] += doc[val]
                        else:
                            yearly_aggregate[val] = doc[val]
                    else:
                        yearly_aggregate[val] = fldsd.NA

            print(f'Aggregate of {year} complete')
            print(f'{yearly_aggregate=}')
            if field is not None:
                filters = {fldsd.YEAR: year, level: curr_level}
                dbc.update_doc(db_nm=dbc.HMDA_DB,
                               collect_nm=agq.AGGR_COLLECTION,
                               filters=filters,
                               update_dict=yearly_aggregate)
            else:
                dbc.insert_doc(db_nm=dbc.HMDA_DB,
                               collect_nm=agq.AGGR_COLLECTION,
                               doc=yearly_aggregate)


def main():
    create_rollup_aggrs(level=agf.REGION)


if __name__ == '__main__':
    main()
