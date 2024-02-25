import hmda.utils.hmda_verif as verif

import backendcore.data.db_connect as dbc
import geo_data.state_query as st

import hmda.flds_descrs as fldsd
import hmda.utils.fix_int_codes as fix_int


def fix_codes(state, year):
    if (verif.codes_are_correct(state, year)):
        print('Codes are correct!')
    else:
        print('Codes are incorrect! Trying to fix')
        fix_int.fix_ints(states=[state], years=[year])


def calc_inc_over_ami(state, year):
    if (verif.inc_div_ami_calcd(state, year)):
        print('Income divided by AMI has been calculated. Moving to next...')
    else:
        print('Income divided by AMI not calculated. Calculating...')
        aggregation_pipeline = [{'$lookup':
                                 {'from': 'ami',
                                  'localField': 'county_code',
                                  'foreignField': 'fips',
                                  'as': 'temp_fips'}},
                                {'$set': {'median_income':
                                 {'$getField':
                                  {'field': 'median_income',
                                   'input':
                                   {'$arrayElemAt':
                                    [{'$filter':
                                     {'input': '$temp_fips',
                                      'as': 'curr',
                                      'cond':
                                      {'$eq':
                                       ['$$curr.year', f'${fldsd.YEAR}']}
                                      }},
                                     0]}
                                   }}}},
                                {'$unset': 'temp_fips'},
                                {'$set':
                                 {'income_div_ami':
                                  {'$cond':
                                   {'if':
                                    {'$or':
                                     [{'$eq': ['$county_code', 'NA']},
                                      {'$eq': ['$income', 'NA']}]},
                                    'then': 'NA',
                                    'else':
                                    {'$round':
                                     [{'$divide':
                                       ['$income',
                                        {'$divide':
                                         ['$median_income', 1000]}
                                        ]},
                                      3]}}}}},
                                {'$out': state}]

        dbc.aggregate(db_nm=dbc.HMDA_DB,
                      collect_nm=state,
                      pipeline=aggregation_pipeline)


def main():

    states = input("What state(s) would you like to run? Enter a comma"
                   " seperated list of state codes, or leave empty for every"
                   " state: \n")
    years = input("What year(s) would you like to run? Enter a comma"
                  " seperated list of years, or leave empty for every"
                  " year (2018-2021): \n")

    if (states == ''):
        states = st.fetch_state_codes()
    else:
        states = states.split(',')

    if (years == ''):
        years = fldsd.YEARS
    else:
        years = years.split(',')
        for i in range(len(years)):
            years[i] = int(years[i])


    print(states)
    for state in states:
        for year in years:
            fix_codes(state, year)
        for year in years:
            calc_inc_over_ami(state, year)


if __name__ == '__main__':
    main()
