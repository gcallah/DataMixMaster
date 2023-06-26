from datetime import datetime

import data.apis as apis
import data.db_connect as dbc
import geo_data.state_query as st

import hmda.aggr_query as agq
import hmda.flds_descrs as fldsd

COUNT = 'count'
AVG = 'average'
MED = 'median'


def add_aggr_fld(states, agg_type, field):
    dbc.connectDB()

    if (agg_type == AVG):
        field_name = field + "_average"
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

    if (agg_type == MED):

        field_name = field + "_median"

        agg_ary = 'valueArray'
        even = 'isEven'
        size = 'size'
        mid = 'middle'
        mid_val = 'middleValue'
        b_mid_val = 'beforeMiddleValue'
        b_mid = 'beforeMiddle'
        mid_avg = 'middleAverage'
        median = 'median'
csc
        for state in states:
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
                print('DOCS ARE!!!!!!!!!!!!!!!!!!!!!!!!!')
                print(doc)

    return True


def add_aggr_api(states):
    for state in states:
        state_code = state[st.STATE_ABBREV]
        state_name = state[st.STATE_NM]
        print('-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-')
        print(state_name)
        api = {
              'name': f'LTV Average for {state_name}',
              'descr': 'Average LTV percentage for the state.',
              'cite': 'HMDA',
              'cat_code': 'HMDA',
              'stype': '1Y',
              'domain': 'average',
              'country': 'USA',
              'API_ID': f'HMDA_LTV_AVG_{state_code}',
              'url': 'https://api.datamixmaster.com/HMDAData/aggregate/list',
              'active': True,
              'cols': {
                'loan_to_value_ratio_average': {
                  'domain': 'average',
                  'rename': f'{state_name}: Mortg. Loan To Value Avg.'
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
              'params': {'fields': 'loan_to_value_ratio_average',
                         'states': state_code},
              'loader': 'UrlLoader',
              'create_date': datetime.today().strftime('%Y/%m/%d'),
              'units': 'Percentage',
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
    STATE_CODES = st.fetch_state_codes()
    STATE_CODES = ['TEST_AK']
    add_aggr_fld(states=STATE_CODES, agg_type=MED, field=fldsd.LOAN_AMT)
    # STATES = st.fetch_states()
    # add_aggr_api(STATES)


if __name__ == '__main__':
    main()
