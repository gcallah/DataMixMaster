"""
This script and the add state data link script should share abstractions.
"""
from common.constants import (
    ERROR,
    SUCCESS,
)

import data.db_connect as dbc

import geo_data.country_fields as cfld
import geo_data.country_query as cqry

CNTRY_CODE = cfld.CNTRY_CODE
DSRC_LINK = cfld.DSRC_LINK
LINK_TEXT = f'[{cfld.COUNTRY_DATA}]($ORIGIN/Report?filter_country_code='


def extract() -> list:
    return cqry.fetch_list()


def add_field(country: dict):
    country[DSRC_LINK] = f'{LINK_TEXT}{country[CNTRY_CODE]})'


def transform(countries: list) -> list:
    for country in countries:
        add_field(country)
    return countries


def create_filter(country: dict) -> dict:
    return {CNTRY_CODE: country[CNTRY_CODE]}


def create_update(country: dict) -> dict:
    return {DSRC_LINK: country[DSRC_LINK]}


def load(countries: list) -> int:
    for country in countries:
        fltr = create_filter(country)
        update = create_update(country)
        print(f'Going to update {country[CNTRY_CODE]} with {fltr=} and {update=}')
        # update_doc will retrun the doc _id if it works.
        ret = dbc.update_doc(cqry.CNTRY_DB, cqry.CNTRY_COLLECT, fltr, update)
        if not ret:
            return ERROR
    return SUCCESS


def main():
    countries = extract()
    countries = transform(countries)
    print(f'{countries=}')
    ret = load(countries)
    if ret != SUCCESS:
        print(f'Error: {ret=}')


if __name__ == '__main__':
    main()
