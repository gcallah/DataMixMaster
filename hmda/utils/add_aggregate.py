from datetime import datetime

import data.apis as apis
import data.db_connect as dbc
import geo_data.state_fields as stf
import geo_data.state_query as st

import hmda.aggr_query as agq
import hmda.flds_descrs as fldsd

COUNT = 'count'
AVG = 'average'
MED = 'median'
DISP_NAME = 'display_name'
ABREV = 'abbreviation'
SUFFIX = 'suffix'

FLD_INF = {
    AVG: {DISP_NAME: 'Average', ABREV: 'AVG', SUFFIX: '_average'},
    MED: {DISP_NAME: 'Median', ABREV: 'MED', SUFFIX: '_median'},
}


def combined_fld_nm(field, aggr_type):
    return field + FLD_INF[aggr_type][SUFFIX]

def add_median_fld(states, field):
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
        print(f'Creating {aggr_type} for {field} aggregate for: {state}')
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


def add_mean_fld(states, field):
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

def add_median_fld_bucketed(states, field):
    '''
    Uses an array to create buckets of fields to calculate the median
    without the use of mongodb aggregates. Need to see if there is a way to
    implement this in the future in mongodb directly
    '''
    return True

def add_aggr_fld(states, aggr_type, field):
    dbc.connectDB()

    field_name = combined_fld_nm(field, aggr_type)
    print(field_name)

    if (aggr_type == AVG):
        add_mean_fld(states, field)

    if (aggr_type == MED):
        add_median_fld(states, field)

    return True


def add_aggr_api(states, aggr_type, field):
    for state in states:
        state_code = state[stf.STATE_CODE]
        state_name = state[stf.STATE_NM]
        print(f'{state_name=}')
        print(f'{state_code=}')
        print(f'{field=}')
        print('-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-')
        type_disp_name = FLD_INF[aggr_type][DISP_NAME]
        type_abrev_name = FLD_INF[aggr_type][ABREV]
        fld_disp_name = fldsd.HMDA_FIELDS[field][fldsd.DISP_NAME]
        fld_abrev = fldsd.HMDA_FIELDS[field][fldsd.ABREV]
        combined_field_name = combined_fld_nm(field, aggr_type)
        units = fldsd.HMDA_FIELDS[field][fldsd.UNITS]
        AVERAGE = 'average'
        api = {
              'name': f'{type_disp_name} {fld_disp_name} for {state_name}',
              'descr': f'{type_disp_name} {fld_disp_name} for {state_name}.',
              'cite': 'HMDA',
              'cat_code': 'HMDA',
              'stype': '1Y',
              'domain': AVERAGE,
              'country': 'USA',
              'API_ID': f'HMDA_{fld_abrev}_{type_abrev_name}_{state_code}',
              'url': 'https://api.datamixmaster.com/HMDAData/aggregate/list',
              'active': True,
              'cols': {
                combined_field_name: {
                  'domain': AVERAGE,
                  'rename':
                  f'{state_name}: Mortg. {fld_disp_name} {type_abrev_name}.'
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
              'params': {'fields': combined_field_name,
                         'states': state_code},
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
        dbc.insert_doc(db_nm=dbc.API_DB, collect_nm=apis.API_COLLECT,
                       doc=api, with_date=False)


def main():
    # state_codes = st.fetch_state_codes()
    # add_aggr_fld(states=state_codes, aggr_type=MED, field=fldsd.LOAN_AMT)
    states = st.fetch_states()
    add_aggr_api(states=states, aggr_type=MED, field=fldsd.LOAN_AMT)


if __name__ == '__main__':
    main()
