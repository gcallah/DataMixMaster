import sys

import backendcore.data.db_connect as dbc
import geo_data.state_query as st

import hmda.flds_descrs as fldsd

YEAR_ARG = 2
STATE_ARG = 1
YEAR_LEN = 4
MAND_ARGS = 2

USAGE = 'verify_correct_does.py [state] [year]'
LIMIT = 99999999


def create_filter(field, length):
    '''
    This creates a mongodb filter that checks whether the field is a string,
    and whether it is either its expected length, or NA.
    This takes advantage of the where field in mongodb where we can directly
    insert javascript, since this would be significantly more complicated
    if written with mongodb conditionals
    '''
    return (f"(typeof(this['{field}']) == 'string' "
            f"&& (this['{field}'] == '{fldsd.NA}' "
            f"|| this['{field}'].length == {length}))")


def codes_are_correct(state, year):
    '''
    Verifies that county code, census tract and derived msa md have the
    correct formatting.
    '''
    dbc.connectDB()

    #TEMP: REMOVE LATER
    return False

    print(f'Verifying county_code, msa_md, and census_tract for {state}'
          f' in the year {year}')
    fltrs = {fldsd.YEAR: year}
    full_count = dbc.count_documents(db_nm=dbc.HMDA_DB, collect_nm=state,
                                     filters=fltrs)


    where_field = create_filter(fldsd.COUNTY, fldsd.COUNTY_LEN)
    where_field += " && " + create_filter(fldsd.MSA_MD, fldsd.MSA_MD_LEN)
    where_field += " && " + create_filter(fldsd.CENSUS_TRACT,
                                          fldsd.CENSUS_TRACT_LEN)
    fltrs['$expr'] = '{' + where_field + '}'
    filter_count = dbc.count_documents(db_nm=dbc.HMDA_DB,
                            collect_nm=state, filters=fltrs)

    print(f'{full_count=}')
    print(f'{filter_count=}')

    count = full_count - filter_count
    if (count == 0):
        print('All County_code, msa_md, and census_tract fields have the'
              ' correct format')
        return True
    else:
        print(f'The number of mortgages without the correct county_code,'
              f'msa_md, or census_tract format are: {count}')
        return False


def inc_div_ami_calcd(state, year):
    '''
    Verifies that income over ami has been calculated for all possible
    mortgages. This excludes those where county_code, income, or
    corresponding ami is NA. Note there may be a way to improve this
    function's runtime with mongodb aggregates or something similar.
    '''
    dbc.connectDB()
    print('Verifying that all possible income div ami have been'
          f' calculated for {state} in {year}.')

    base_fltr = {fldsd.YEAR: year}
    num_docs = dbc.count_documents(db_nm=dbc.HMDA_DB, collect_nm=state,
                                   filters=base_fltr)
    print(f'Total number of mortgages: {num_docs}')

    tot_fltr = {fldsd.YEAR: year}
    tot_fltr[fldsd.INC_DIV_AMI] = {'$ne': fldsd.NA, '$type': 'number'}

    tot_count = dbc.count_documents(db_nm=dbc.HMDA_DB, collect_nm=state,
                                    filters=tot_fltr)
    print(f'Number of calculations completed: {tot_count}')

    ne_fltr = {fldsd.YEAR: year}
    ne_fltr['$or'] = [{'county_code': fldsd.NA}, {'income': fldsd.NA}]
    ne_count = dbc.count_documents(db_nm=dbc.HMDA_DB, collect_nm=state,
                                   filters=ne_fltr)
    print(f'Number of mortgages which cannot be calculated: {ne_count}')

    diff = num_docs - (ne_count + tot_count)

    if (diff == 0):
        print('Every mortgage has either had inc_div_ami calculated'
              ' or is exempt')
        return True
    else:
        print(f'There are {diff} docs that have not had inc_div_ami'
              ' calculated that are not exempt')
        return False


def main():
    if len(sys.argv) < MAND_ARGS + 1:
        print(USAGE)
        exit(1)
    state = sys.argv[STATE_ARG]
    year = sys.argv[YEAR_ARG]
    assert len(year) == YEAR_LEN
    year = int(year)

    YEARS = fldsd.YEARS
    states = st.fetch_state_codes()

    for state in states:
        for year in YEARS:
            codes_are_correct(state, year)
            inc_div_ami_calcd(state, year)


if __name__ == '__main__':
    main()
