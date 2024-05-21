from datetime import datetime

from common.constants import STD_DATE_FORMAT

from api_server.consts import (
    ACCESS_TOKEN,
    HMDA_ACCESS_TOKEN,
)

from common.api_consts import (
    ACTIVE,
    ANY,
    ALL,
    API_ID,
    API_SUBSET,
    BY_COL_NM,
    CAT_CODE,
    CITE,
    COLS,
    COL_HDR_PATH,
    COUNTRY,
    CREATE_DATE,
    DATA_COL,
    DATA_COL_LEGACY,
    DATA_PATH,
    DESCR,
    DICT,
    DICT_TYPE,
    DOMAIN,
    DTYPE,
    KEY,
    KEY_TYPE,
    LEGACY,
    LIST,
    NAME,
    PARAMS,
    PATHING_LEGACY,
    PK_FMT,
    PK_NM,
    POS,
    POS_SINGLE,
    POS_TYPE,
    RENAME,
    SOURCE,
    STATE_CODE,
    STRUCT,
    STYPE,
    TIME_SERIES,
    UNITS,
    URL,
    VAL,
)
import backendcore.data.db_connect as dbc
import api_data.api_query as apis

import geo_data.division_query as divq
import geo_data.geo_entities as gutil
import geo_data.region_query as regq
from geo_data.region_consts import REGION
import geo_data.state_query as stq
import geo_data.state_fields as stf

import hmda.aggr_query as agq
import hmda.flds_descrs as fldsd
import hmda.utils.aggr_util_flds as agflds

COUNT = 'count'

LTV_FLTR = {'$ne': {'$type': 'string'}, '$lt': 150}


def combined_fld_nm(field, aggr_type):
    return agflds.FLD_INF[aggr_type][agflds.PREFIX] + field


def add_median_fld(states, field, fld_nm, years):
    '''
    Calculates the median for a list of states and adds appropriate fields
    to the aggregate collection
    '''

    agg_ary = 'valueArray'
    even = 'isEven'
    size = 'size'
    mid = 'middle'
    mid_val = 'middleValue'
    b_mid_val = 'beforeMiddleValue'
    b_mid = 'beforeMiddle'
    mid_avg = 'middleAverage'
    median = 'median'

    for state in states:
        print(f'Creating aggregate for {field} aggregate for: {state}')
        PIPELINE = [{"$match":
                     {field: {'$ne': {"$type": "string"}}}},
                    {"$sort":
                     {field: 1}},
                    {'$group':
                     {'_id': (f'${fldsd.YEAR}'),
                      agg_ary: {'$push': f'${field}'}}},
                    {'$project':
                     {agg_ary: 1,
                      size: {f'${size}': [f'${agg_ary}']}}},
                    {'$project':
                     {agg_ary: 1,
                      size: 1,
                      even: {'$eq': [{'$mod': [f'${size}', 2]}, 0]},
                      mid: {'$trunc': {'$divide': [f'${size}', 2]}}}},
                    {'$project':
                     {agg_ary: 1,
                      size: 1,
                      even: 1,
                      mid: 1,
                      b_mid: {'$subtract': [f'${mid}', 1]}}},
                    {'$project':
                     {agg_ary: 1,
                      size: 1,
                      even: 1,
                      mid: 1,
                      b_mid: 1,
                      b_mid_val:
                      {'$arrayElemAt': [f'${agg_ary}', f'${b_mid}']},
                      mid_val:
                      {'$arrayElemAt': [f'${agg_ary}', f'${mid}']}}},
                    {'$project':
                     {agg_ary: 1,
                      size: 1,
                      even: 1,
                      mid: 1,
                      mid_val: 1,
                      b_mid: 1,
                      b_mid_val: 1,
                      mid_avg:
                      {'$divide':
                       [{'$add': [f'${b_mid_val}', f'${mid_val}']}, 2]}}},
                    {'$project': {median:
                                  {'$cond':
                                   {'if': f'${even}',
                                    'then': f'${mid_avg}',
                                    'else':
                                    {'$arrayElemAt':
                                     [f'${agg_ary}', f'${mid}']}}}}}
                    ]

        docs = dbc.aggregate(db_nm=dbc.HMDA_DB,
                             collect_nm=state,
                             pipeline=PIPELINE)
        for doc in docs:
            print(doc)
            year = doc['_id']
            filters = {fldsd.YEAR: year, fldsd.STATE: state}
            dbc.update_fld(db_nm=dbc.HMDA_DB,
                           collect_nm=agq.AGGR_COLLECTION,
                           fld_nm=fld_nm,
                           filters=filters, fld_val=doc[median])

    for year in years:
        filters = {fldsd.YEAR: year, fldsd.COUNTRY: 'USA'}
        dbc.update_fld(db_nm=dbc.HMDA_DB,
                       collect_nm=agq.AGGR_COLLECTION,
                       fld_nm=fld_nm,
                       filters=filters, fld_val='NA')


def add_mean_fld(
    codes, field, fld_nm, fld_count_nm, geo_level, fld_fltr, years
):
    '''
    Calculates the mean for a list of states and adds appropriate fields
    to the aggregate collection
    '''

    if geo_level == agflds.STATE:
        # State level aggregation must be ran first, in order to count the
        # number of documents used to achieve its mean.
        for code in codes:
            print(f'Creating aggregate for: {code}')
            PIPELINE = [{"$match": {field: fld_fltr}},
                        {'$group': {'_id': (f'${fldsd.YEAR}'),
                         (fld_nm): {'$avg': f'${field}'},
                         COUNT: {'$sum': 1}
                         }},
                        {'$set': {fld_nm: f'${fld_nm}'}}]

            docs = dbc.aggregate(db_nm=dbc.HMDA_DB,
                                 collect_nm=code,
                                 pipeline=PIPELINE)

            for doc in docs:
                year = doc['_id']
                filters = {fldsd.YEAR: year, fldsd.STATE: code}
                update_dict = {fld_nm: doc[fld_nm], fld_count_nm: doc[COUNT]}
                dbc.update_doc(db_nm=dbc.HMDA_DB,
                               collect_nm=agq.AGGR_COLLECTION,
                               update_dict=update_dict,
                               filters=filters)

    elif (geo_level in [agflds.DIVISION, REGION, agflds.CNTRY]):
        # Relies on the count and mean values from lower geo levels.
        for code in codes:
            print(f'Current code is: {code}')
            for year in years:
                print(f'Current year is: {year}')
                dividend = 0
                divisor = 0
                print(geo_level)
                print(code)
                print(gutil.get_all_sub_lvls(level=geo_level, codes=[code]))
                for sub_code in gutil.get_all_sub_lvls(level=geo_level,
                                                       codes=[code]):
                    filters = {gutil.get_sub_lvl_code(geo_level): sub_code,
                               fldsd.YEAR: year}
                    projection = [fld_nm, fld_count_nm]
                    doc = dbc.select(db_nm=dbc.HMDA_DB,
                                     collect_nm=agq.AGGR_COLLECTION,
                                     filters=filters,
                                     proj=projection,
                                     limit=9999999)
                    if (len(doc) != 1):
                        print("Unexpected error, more than one document for "
                              " the subcode and year.")
                        return False
                    else:
                        dividend += doc[0][fld_nm] * doc[0][fld_count_nm]
                        divisor += doc[0][fld_count_nm]

                mean = dividend / divisor

                filters = {fldsd.YEAR: year,
                           gutil.get_lvl_code(geo_level): code}
                update_dict = {fld_nm: mean, fld_count_nm: divisor}
                dbc.update_doc(db_nm=dbc.HMDA_DB,
                               collect_nm=agq.AGGR_COLLECTION,
                               update_dict=update_dict,
                               filters=filters)

    else:
        raise ValueError("Geo level is not a valid value. Must be state, "
                         "division, region of country. Refer to aggr_flds.")


def add_median_linear_dist_fld(states, field, fld_nm, years):
    '''
    Uses an array to create buckets of fields to calculate the median
    without the use of mongodb aggregates. Need to see if there is a way to
    implement this in the future in mongodb directly
    '''
    for state in states:
        print(f'Processing the state {state}')
        for year in years:
            print(f'Calculating for the year {year}')
            filters = {fldsd.YEAR: year, field: {'$nin': [fldsd.NA, 'Exempt']}}
            proj = {fldsd.YEAR: 1, field: 1, dbc.DB_ID: 0}
            docs = dbc.select_cursor(db_nm=dbc.HMDA_DB,
                                     collect_nm=state,
                                     filters=filters,
                                     proj=proj,
                                     limit=99999999)
            count_dict = {}
            num_docs = 0
            for doc in docs:
                num_docs += 1
                curr_val = doc[field]
                if curr_val in count_dict:
                    count_dict[curr_val] += 1
                else:
                    count_dict[curr_val] = 1

            is_even = ((num_docs % 2) == 0)
            mid_pos = num_docs // 2 + 1

            # Here we use the field choices in field descriptions in order
            # to sort the count dictionary
            choices = fldsd.HMDA_FIELDS[field][fldsd.CHOICES]
            count_list = []
            curr_count = 0
            first_val = 0
            second_val = 0
            first_high = 0
            second_pos = 0
            second_high = 0
            second_low = 0
            pos_size = 0
            for choice in choices:
                curr_choice = choices[choice]
                choice_val = curr_choice[fldsd.DESCR]
                if choice_val in count_dict:
                    curr_size = count_dict[choice_val]
                    prev_count = curr_count
                    curr_count += curr_size
                    low_val = curr_choice[fldsd.LOW_VAL]
                    high_val = curr_choice[fldsd.HI_VAL]
                    count_list.append({choice_val: count_dict[choice_val]})
                    if (curr_count >= mid_pos - 1) and (first_val == 0):
                        first_val = curr_choice[fldsd.MID_VAL]
                        first_high = high_val
                    if curr_count >= (mid_pos):
                        second_val = curr_choice[fldsd.MID_VAL]
                        second_high = high_val
                        second_low = low_val
                        second_pos = mid_pos - prev_count
                        pos_size = curr_size
                        break

            if (len(count_list) == 0):
                print('There are no valid medians to calculate for the year'
                      f'{year}')
            else:
                if is_even:
                    if (first_val == second_val):
                        median_val = (first_val + second_val) / 2
                        lin_med = ((second_pos - 0.5) / (pos_size) *
                                   (second_high - second_low)) + second_low
                    else:
                        median_val = (second_low + first_high) / 2
                        lin_med = (second_low + first_high) / 2
                else:
                    median_val = second_val
                    lin_med = (second_pos / (pos_size) *
                               (second_high - second_low)) + second_low

                print(f'Median is: {median_val}')
                print(f'Linear median is: {lin_med}')
                filters = {fldsd.YEAR: year, fldsd.STATE: state}
                dbc.update_fld(db_nm=dbc.HMDA_DB,
                               collect_nm=agq.AGGR_COLLECTION,
                               fld_nm=fld_nm,
                               filters=filters, fld_val=lin_med)

    # Setting national value to NA for now
    for year in years:
        filters = {fldsd.YEAR: year, fldsd.COUNTRY: 'USA'}
        dbc.update_fld(db_nm=dbc.HMDA_DB,
                       collect_nm=agq.AGGR_COLLECTION,
                       fld_nm=fld_nm,
                       filters=filters, fld_val='NA')

    return True


def add_aggr_fld(
    aggr_type, field, geo_level, fld_fltr=None, years=fldsd.YEARS
):
    dbc.connectDB()
    fld_nm = combined_fld_nm(field, aggr_type)
    fld_count_nm = fld_nm + "_count"
    codes = gutil.get_all_of_lvl(geo_level)

    match aggr_type:
        case agflds.AVG:
            add_mean_fld(codes,
                         field,
                         fld_nm,
                         fld_count_nm,
                         geo_level,
                         fld_fltr,
                         years)
        case agflds.MED:
            add_median_fld(codes, field, fld_nm, years)
        case agflds.MED_LIN_DIST:
            add_median_linear_dist_fld(codes, field, fld_nm, years)
        case _:
            print('Not a valid aggregation type. Stopping.')
            return False

    return True


def add_aggr_api(areas, aggr_type, field, geo_level):
    for area in areas:
        area_code = areas[area][stf.STATE_CODE]
        area_name = areas[area][stf.STATE_NM]
        if geo_level == REGION:
            area_name += " " + agflds.REG_DISP
        elif geo_level == agflds.DIVISION:
            area_name += " " + agflds.DIV_DISP
        print('-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-')
        print(f'{area_name=}')
        print(f'{area_code=}')
        print(f'{field=}')
        fld_data = fldsd.HMDA_FIELDS[field]
        type_disp_name = agflds.FLD_INF[aggr_type][agflds.DISP_NAME]
        type_abrev_name = agflds.FLD_INF[aggr_type][agflds.ABREV]
        fld_disp_name = fld_data[fldsd.DISP_NAME]
        fld_abrev = fld_data[fldsd.ABREV]
        combined_fld_name = combined_fld_nm(field, aggr_type)
        units = fld_data[fldsd.UNITS]
        descr = fldsd.HMDA_FIELDS[combined_fld_name][fldsd.DESCR]
        AVERAGE = 'average'
        final_name = f'{area_name}: {type_disp_name} {fld_disp_name}'
        api = {
              NAME: final_name,
              DESCR: descr,
              CITE: 'HMDA',
              CAT_CODE: 'HMDA',
              STYPE: '1Y',
              DOMAIN: AVERAGE,
              COUNTRY: 'USA',
              API_ID: f'HMDA_{fld_abrev}_{type_abrev_name}_{area_code}',
              URL: 'https://api.datamixmaster.com/HMDAData/aggregate'
                   f'/{geo_level}/{area_code}/{combined_fld_name}',
              ACTIVE: True,
              COLS: {
                combined_fld_name: {
                  RENAME: final_name,
                },
                fldsd.YEAR: {RENAME: 'Year'},
              },
              API_SUBSET: {'KouKou': 0, 'SFA': 1, 'Africa': 0, 'Test': 0},
              DTYPE: TIME_SERIES,
              'format': 'json',
              DATA_PATH: [
                          {STRUCT: DICT,
                           DICT_TYPE: VAL,
                           POS_TYPE: POS_SINGLE,
                           POS: 'Mortgage Aggregates'},
                          {STRUCT: LIST, POS_TYPE: ALL},
                          {STRUCT: DICT, DICT_TYPE: VAL, POS_TYPE: ALL}],
              COL_HDR_PATH: [
                             {STRUCT: DICT,
                              DICT_TYPE: VAL,
                              POS_TYPE: POS_SINGLE,
                              POS: 'Mortgage Aggregates'},
                             {STRUCT: LIST, POS_TYPE: ANY},
                             {STRUCT: DICT, DICT_TYPE: KEY, POS_TYPE: ALL}],
              LEGACY: {PATHING_LEGACY: False, DATA_COL_LEGACY: False},
              PARAMS: {ACCESS_TOKEN: HMDA_ACCESS_TOKEN},
              'loader': 'UrlLoader',
              CREATE_DATE: datetime.today().strftime('%Y/%m/%d'),
              UNITS: units,
              'start_date': '2018',
              KEY_TYPE: BY_COL_NM,
              PK_NM: fldsd.YEAR,
              SOURCE: 'HMDA',
              PK_FMT: '%Y',
              DATA_COL: combined_fld_name,
            }

        if geo_level == agflds.STATE:
            api[STATE_CODE] = area_code

        print(api)
        dbc.insert_doc(db_nm=dbc.API_DB, collect_nm=apis.API_COLLECT,
                       doc=api, with_date=False)


def main():
    """
    add_aggr_fld(aggr_type=agflds.MED_LIN_DIST,
                 field=fldsd.DEBT_TO_INC,
                 geo_level=agflds.STATE,
                 fld_fltr=LTV_FLTR,
                 years=[2022])
    """
    # areas={"USA":{'code':'USA', 'name':'USA'}}
    areas = stq.fetch_dict()
    add_aggr_api(areas=areas,
                 geo_level=agflds.STATE,
                 aggr_type=agflds.MED_LIN_DIST,
                 field=fldsd.DEBT_TO_INC)


if __name__ == '__main__':
    main()
