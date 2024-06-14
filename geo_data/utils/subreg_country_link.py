"""
Read county populations and areas per state into our DB.
"""

from backendcore.data.fields import ORIGIN

from geo_data.un_subregion_fields import (
    COUNTRY_LINK,
    UN_SUBREGION,
    COUNTRIES,
)
import geo_data.un_subregion_query as usqry

from geo_data.utils.subunit_link import insert_link

USAGE = 'subreg_country_link.py'
FUNCTION = 'misc'
GEO_ENT = COUNTRIES
RESULTS = 'results'
SEARCH_BY = UN_SUBREGION
BASE_URL = f'{ORIGIN}/{FUNCTION}/{GEO_ENT}/{RESULTS}?{SEARCH_BY}='
LINK_FLD = COUNTRY_LINK
LINK_STR = COUNTRIES
DB = usqry.SUB_REG_DB
COLLECT = usqry.SUB_REG_COLLECT
QUERY_MOD = usqry


def main():
    insert_link(DB, COLLECT, QUERY_MOD, BASE_URL, LINK_STR, LINK_FLD)


if __name__ == '__main__':
    main()
