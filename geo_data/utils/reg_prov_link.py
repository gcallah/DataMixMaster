"""
Read county populations and areas per state into our DB.
"""
import backendcore.data.db_connect as dbc

from backendcore.data.fields import ORIGIN

from geo_data.can_prov_fields import REGION
from geo_data.can_region_fields import (
    PROV_LINK,
    PROVINCES,
)
import geo_data.can_region_query as crqry

from geo_data.utils.subunit_link import insert_link

USAGE = 'reg_prov_link.py'
FUNCTION = 'misc'
GEO_ENT = 'Canadian_Provinces'
RESULTS = 'results'
SEARCH_BY = REGION
BASE_URL = f'{ORIGIN}/{FUNCTION}/{GEO_ENT}/{RESULTS}?{SEARCH_BY}='
LINK_FLD = PROV_LINK
LINK_STR = PROVINCES
DB = crqry.REGION_DB
COLLECT = crqry.REGION_COLLECT
QUERY_MOD = crqry


def main():
    insert_link(DB, COLLECT, QUERY_MOD, BASE_URL, LINK_STR, LINK_FLD)


if __name__ == '__main__':
    main()
