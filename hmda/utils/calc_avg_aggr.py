from datetime import datetime

from api_server.consts import (
    ACCESS_TOKEN,
    HMDA_ACCESS_TOKEN,
)
import data.apis as apis
import data.db_connect as dbc
import geo_data.state_fields as stf
import geo_data.state_query as st
import geo_data.division_query as divq
import geo_data.region_query as regq

import hmda.aggr_query as agq
import hmda.flds_descrs as fldsd
import hmda.utils.aggr_flds as agflds

COUNT = 'count'


def combined_fld_nm(field, aggr_type):
    return agflds.FLD_INF[aggr_type][agflds.PREFIX] + field


def add_median_fld(states, field, field_name):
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
                           fld_nm=field_name,
                           filters=filters, fld_val=doc[median])

    for year in fldsd.YEARS:
        filters = {fldsd.YEAR: year, fldsd.COUNTRY: 'USA'}
        dbc.update_fld(db_nm=dbc.HMDA_DB,
                       collect_nm=agq.AGGR_COLLECTION,
                       fld_nm=field_name,
                       filters=filters, fld_val='NA')


def add_mean_fld(states, field, field_name):
    '''
    Calculates the mean for a list of states and adds appropriate fields
    to the aggregate collection
    '''
    national_data = {2018: [], 2019: [], 2020: [], 2021: []}

    for state in states:
        print(f'Creating aggregate for: {state}')
        PIPELINE = [{"$match": {field: {'$ne': {"$type": "string"},
                     '$lt': 150}}},
                    {'$group': {'_id': (f'${fldsd.YEAR}'),
                     (field_name): {'$avg': f'${field}'},
                     COUNT: {'$sum': 1}
                     }},
                    {'$set': {field_name: {'$round':
                                           [f'${field_name}', 2]}}}]

        docs = dbc.aggregate(db_nm=dbc.HMDA_DB,
                             collect_nm=state,
                             pipeline=PIPELINE)

        for doc in docs:
            national_data[doc['_id']].append(doc)
            year = doc['_id']
            filters = {fldsd.YEAR: year, fldsd.STATE: state}
            print(doc)
            print(doc[field_name])
            dbc.update_fld(db_nm=dbc.HMDA_DB,
                           collect_nm=agq.AGGR_COLLECTION,
                           fld_nm=field_name,
                           filters=filters, fld_val=doc[field_name])

    # For average aggregates, we keep track of each average for state and
    # year, as well as the number of mortgages used to calculate it. Then
    # once all the states are done running, we use those values to
    # calculate the national aggregate manually

    for year in fldsd.YEARS:
        dividend = 0
        divisor = 0

        for doc in national_data[year]:
            doc_count = doc[COUNT]
            divisor += doc_count
            dividend += doc[field_name]*doc_count

        national_average = round((dividend/divisor), 2)
        print(f'In the year {year}, {national_average=}')

        filters = {fldsd.YEAR: year, fldsd.COUNTRY: 'USA'}
        dbc.update_fld(db_nm=dbc.HMDA_DB,
                       collect_nm=agq.AGGR_COLLECTION,
                       fld_nm=field_name,
                       filters=filters, fld_val=national_average)


def add_median_linear_dist_fld(states, field, field_name):
    '''
    Uses an array to create buckets of fields to calculate the median
    without the use of mongodb aggregates. Need to see if there is a way to
    implement this in the future in mongodb directly
    '''
    years = fldsd.YEARS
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

                lin_med = round(lin_med, 2)
                print(f'Median is: {median_val}')
                print(f'Linear median is: {lin_med}')
                filters = {fldsd.YEAR: year, fldsd.STATE: state}
                dbc.update_fld(db_nm=dbc.HMDA_DB,
                               collect_nm=agq.AGGR_COLLECTION,
                               fld_nm=field_name,
                               filters=filters, fld_val=lin_med)

    # Setting national value to NA for now
    for year in years:
        filters = {fldsd.YEAR: year, fldsd.COUNTRY: 'USA'}
        dbc.update_fld(db_nm=dbc.HMDA_DB,
                       collect_nm=agq.AGGR_COLLECTION,
                       fld_nm=field_name,
                       filters=filters, fld_val='NA')

    return True


def add_aggr_fld(states, aggr_type, field):
    dbc.connectDB()
    field_name = combined_fld_nm(field, aggr_type)

    match aggr_type:
        case agflds.AVG:
            add_mean_fld(states, field, field_name)
        case agflds.MED:
            add_median_fld(states, field, field_name)
        case agflds.MED_LIN_DIST:
            add_median_linear_dist_fld(states, field, field_name)
        case _:
            print('Not a valid aggregation type. Stopping.')
            return False

    return True


def add_aggr_api(areas, aggr_type, field):
    for area in areas:
        area_code = areas[area][stf.STATE_CODE]
        area_name = areas[area][stf.STATE_NM]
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
        combined_disp = fldsd.HMDA_FIELDS[combined_fld_name][fldsd.DISP_NAME]
        units = fld_data[fldsd.UNITS]
        descr = fldsd.HMDA_FIELDS[combined_fld_name][fldsd.DESCR]
        AVERAGE = 'average'
        final_name = f'{area_name}: {type_disp_name} {fld_disp_name}'
        api = {
              'name': final_name,
              'descr': descr,
              'cite': 'HMDA',
              'cat_code': 'HMDA',
              'stype': '1Y',
              'domain': AVERAGE,
              'country': 'USA',
              'API_ID': f'HMDA_{fld_abrev}_{type_abrev_name}_{area_code}',
              'url': 'https://api.datamixmaster.com/HMDAData/aggregate/list',
              'active': True,
              'cols': {
                combined_disp: {
                  'domain': AVERAGE,
                  'rename': final_name,
                },
                'activity_year': {'rename': 'Year'},
                'state_code': {'drop': True}
              },
              'APIsubset': {'KouKou': 0, 'SFA': 1, 'Africa': 0, 'Test': 0},
              'dtype': 'time series',
              'format': 'json',
              'col_hdr_path': ['Mortgage Aggregates'],
              'col_hdr_kind': 'key',
              'data_path': ['Mortgage Aggregates'],
              'data_kind': 'value',
              'params': {'fields': combined_fld_name,
                         'states': area_code,
                         ACCESS_TOKEN: HMDA_ACCESS_TOKEN,
                         },
              'loader': 'UrlLoader',
              'create_date': datetime.today().strftime('%Y/%m/%d'),
              'units': units,
              'start_date': '2018',
              'key_type': 'BY_NAME',
              'pk_nm': 'activity_year',
              'source': 'HMDA',
              'pk_fmt': '%Y'
            }
        print(api)
        """
        dbc.insert_doc(db_nm=dbc.API_DB, collect_nm=apis.API_COLLECT,
                       doc=api, with_date=False)
        """


def main():
    # state_codes = st.fetch_state_codes()
    # add_aggr_fld(states=state_codes,
    #              aggr_type=agflds.MED_LIN_DIST,
    #              field=fldsd.DEBT_TO_INC)
    states = regq.fetch_dict()
    print(states)
    """
    add_aggr_api(states=states,
                 aggr_type=agflds.AVG,
                 field=fldsd.LTV)
    """


if __name__ == '__main__':
    main()
