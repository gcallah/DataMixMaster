import sys
import data.db_connect as dbc
import hmda.flds_descrs as fldsd

YEAR_ARG = 2
STATE_ARG = 1
YEAR_LEN = 4
MAND_ARGS = 2

USAGE = 'verify_correct_does.py [state] [year]'

def create_filter(fltrs, field):
    '''
    This creates a mongodb filter that checks whether the field is a string,
    and whether it is either its expected length, or NA. Searches for
    incorrect formats specifically.
    '''
    fltrs[field] = {'$type':'int'}



def verify_codes(state, year):
    '''
    Verifies that county code, census tract and derived msa md have the
    correct formatting.
    '''
    dbc.connectDB()

    print(f'Verifying county_code, msa_md, and census_tract for {state} in the year {year}')
    fltrs = {fldsd.YEAR: year}
    create_filter(fltrs, fldsd.COUNTY)
    create_filter(fltrs, fldsd.MSA_MD)
    create_filter(fltrs, fldsd.CENSUS_TRACT)
    count = len(dbc.select(db_nm=dbc.HMDA_DB, collect_nm=state,
                      filters=fltrs, limit=99999999))
    if (count == 0):
        print('All County_code, msa_md, and census_tract fields have the'
              ' correct format')
    else:
        print(f'The number of mortgages without the correct county_code,'
                'msa_md, or census_tract format are: {count}')


def main():
    if len(sys.argv) < MAND_ARGS + 1:
        print(USAGE)
        exit(1)
    state = sys.argv[STATE_ARG]
    year = sys.argv[YEAR_ARG]
    assert len(year) == YEAR_LEN
    year = int(year)

    verify_codes(state, year)


if __name__ == '__main__':
    main()
