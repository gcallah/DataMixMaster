import sys
import data.db_connect as dbc
import hmda.flds_descrs as fldsd

YEAR_ARG = 2
STATE_ARG = 1
YEAR_LEN = 4
MAND_ARGS = 2

USAGE = 'verify_correct_does.py [state] [year]'


def create_filter(field, length):
    '''
    This creates a mongodb filter that checks whether the field is a string,
    and whether it is either its expected length, or NA.
    This takes advantage of the where field in mongodb where we can directly
    insert javascript, since this would be significantly more complicated
    if written with mongodb conditionals
    '''
    return f"(typeof(this['{field}']) == 'string' && (this['{field}'] == 'NA'"
    " || this['{field}'].length == {length}))"


def codes_are_correct(state, year):
    '''
    Verifies that county code, census tract and derived msa md have the
    correct formatting.
    '''
    dbc.connectDB()

    print(f'Verifying county_code, msa_md, and census_tract for {state}'
          f' in the year {year}')
    fltrs = {fldsd.YEAR: year}
    full_count = len(dbc.select(db_nm=dbc.HMDA_DB, collect_nm=state,
                     filters=fltrs, limit=99999999))

    where_field = create_filter(fldsd.COUNTY, fldsd.COUNTY_LEN)
    where_field += " && " + create_filter(fldsd.MSA_MD, fldsd.MSA_MD_LEN)
    where_field += " && " + create_filter(fldsd.CENSUS_TRACT,
                                          fldsd.CENSUS_TRACT_LEN)
    fltrs['$where'] = where_field
    filter_count = len(dbc.select(db_nm=dbc.HMDA_DB, collect_nm=state,
                       filters=fltrs, limit=99999999))

    count = full_count - filter_count
    if (count == 0):
        print('All County_code, msa_md, and census_tract fields have the'
              ' correct format')
        return True
    else:
        print(f'The number of mortgages without the correct county_code,'
              f'msa_md, or census_tract format are: {count}')
        return False


def main():
    if len(sys.argv) < MAND_ARGS + 1:
        print(USAGE)
        exit(1)
    state = sys.argv[STATE_ARG]
    year = sys.argv[YEAR_ARG]
    assert len(year) == YEAR_LEN
    year = int(year)

    codes_are_correct(state, year)


if __name__ == '__main__':
    main()
