"""
Read country populations and areas per state into our DB.
"""
import sys
import csv
from geo_data.utils.check_if_prod import check_db

import backendcore.data.db_connect as dbc

from geo_data.consts import (
    POP2020,
)

from geo_data.country_fields import (
    AREA,
    DENSITY,
    FERT_RATE,
    MED_AGE,
    MIGRANTS,
)

from geo_data.country_query import (
    CNTRY_CODE,
    CNTRY_COLLECT,
    CNTRY_DB,
    CNTRY_NM,
)

MAND_ARGS = 1
USAGE = 'country_pops.py [CSV_FILE]'
FILENM_ARG = 1

NAME_POS = 1
POP_POS = 2
DENSITY_POS = 3
AREA_POS = 4
MIGRANTS_POS = 5
FERTILITY_RATE_POS = 6
MEDIAN_AGE_POS = 7


def fix_int(fld: str) -> int:
    fixed = fld.strip("'")
    fixed = fixed.replace(',', '')
    try:
        fixed = int(fixed)
    except ValueError:
        fixed = 'NA'
    return fixed


def fix_float(area: str) -> float:
    fixed = area.strip("'")
    fixed = fixed.replace(',', '')
    try:
        fixed = float(fixed)
    except ValueError:
        fixed = 'NA'
    return fixed


def parse_input(filenm):
    countries = []
    with open(filenm, newline='') as f:
        reader = csv.reader(f, delimiter=',')
        i = 0
        for row in reader:
            if i < 2:  # two header rows!
                i += 1
                continue
            country = {}
            country[CNTRY_NM] = row[NAME_POS]
            country[POP2020] = fix_int(row[POP_POS])
            country[AREA] = fix_int(row[AREA_POS])
            country[DENSITY] = fix_int(row[DENSITY_POS])
            country[MIGRANTS] = fix_int(row[MIGRANTS_POS])
            country[FERT_RATE] = fix_float(row[FERTILITY_RATE_POS])
            country[MED_AGE] = fix_int(row[MEDIAN_AGE_POS])
            countries.append(country)
            i += 1
            # if i > 40:
            #     break
    return countries


def insert_new_flds(countries):
    for country in countries:
        country_nm = country[CNTRY_NM]
        filters = {CNTRY_NM: country_nm}
        del country[CNTRY_NM]
        # print(f'Going to update {CNTRY_DB=}, '
        #       + f'{CNTRY_COLLECT=}, with {filters=} and {country=}')
        ret = dbc.update_doc(CNTRY_DB, CNTRY_COLLECT, filters, country)
        if ret.matched_count == 0:
            print(country_nm)
        # print(f'{ret.matched_count=}')
        # print(f'{ret.modified_count=}')


def main():
    check_db()
    if len(sys.argv) < MAND_ARGS + 1:
        print(USAGE)
        exit(1)
    print(f'Running country pop fields load')
    filenm = sys.argv[FILENM_ARG]
    countries = parse_input(filenm)
    print(f'{countries=}')
    insert_new_flds(countries)


if __name__ == '__main__':
    main()
