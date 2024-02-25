
"""
Eliminate 'More' links for census tracts for which Google has no data.
"""
import sys

import backendcore.data.db_connect as dbc

from geo_data.census_tract_fields import CENSUS_TRACT, MORE_INFO

import geo_data.census_tract_query as ctqry


def get_google_tracts(tract_file: str) -> dict:
    tracts = {}
    with open(tract_file) as ct_file:
        for line in ct_file:
            tract = line.rstrip()
            tracts[tract] = 1
    return tracts


def get_our_tracts() -> list:
    return ctqry.get_codes()


def elim_links(gtracts: dict, dtracts: dict):
    for tract in dtracts:
        if tract not in gtracts:
            print(f'{tract} not in Google data.')
            dbc.update_fld(ctqry.CTRACT_DB,
                           ctqry.CTRACT_COLLECT,
                           {CENSUS_TRACT: tract},
                           MORE_INFO, '')



def main():
    if len(sys.argv) < 2:
        print('USAGE: elim_more_for_bad_ctracts.py [TRACT_FILE]')
        exit(1)
    tract_file = sys.argv[1]
    print('Eliminating non-working census tract links.')
    gtracts = get_google_tracts(tract_file)
    # print(f'{gtracts=}')
    dtracts = get_our_tracts()
    # print(f'{dtracts=}')
    elim_links(gtracts, dtracts)


if __name__ == '__main__':
    main()
