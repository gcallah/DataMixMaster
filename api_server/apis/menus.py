"""
Manages various menus we serve.
"""
from http import HTTPStatus

import werkzeug.exceptions as wz

from flask_restx import Namespace, Resource

from api_server.consts import (  # noqa F401
    AMI,
    AMIS,
    CAN_PROV,
    CAN_PROVS,
    CAN_REGION,
    CAN_REGIONS,
    CENSUS_TRACTS,
    COUNTRIES,
    DMM_DATA,
    GEO_DATA,
    LIST,
    MAP,
    MENUS,
    MSA,
    MSAS,
    USCNT,
    USCNTS,
    USDIVISION,
    USDIVISIONS,
    USREGION,
    USREGIONS,
    USSTATE,
    USSTATES,
    UNREGIONS,
    UNSUBREGION,
    UNSUBREGIONS,
)
from geo_data.un_region_consts import (UN_REGION)

api = Namespace(MENUS, 'Serving various menus info.')

URL = 'url'
KEY = 'key'
RETURN = 'return'

TEST_MENU_ITEMS = [
    {
        URL: '/something/to/do',
        KEY: 'foo',
    },
    {
        URL: '/something/not/to/do',
        KEY: 'bar',
    },
]

REQ_FLDS = [URL, KEY]


class Menu():
    def __init__(self, title, menu_items):
        if not isinstance(title, str):
            raise TypeError(f'Bad type for name: {type(title)=}')
        self.title = title
        for item in menu_items:
            for fld in REQ_FLDS:
                if fld not in item:
                    raise ValueError(f'All menu items must include {fld}.')
        self.menu_items = menu_items

    def to_json(self):
        return {
            self.title: self.menu_items,
        }


GEO_TITLE = 'Geographical Data'
NOT_FOUND = -1
AMI_BASE = f'/{DMM_DATA}/{AMI}'
CAN_PROV_BASE = f'/{GEO_DATA}/{CAN_PROV}'
CAN_REGION_BASE = f'/{GEO_DATA}/{CAN_REGION}'
CENSUS_TRACT_BASE = f'/{GEO_DATA}/{CENSUS_TRACTS}'
COUNTY_BASE = f'/{GEO_DATA}/{USCNT}'
COUNTRY_BASE = f'/{GEO_DATA}/{COUNTRIES}'
DIVISION_BASE = f'/{GEO_DATA}/{USDIVISION}'
MSA_BASE = f'/{GEO_DATA}/{MSA}'
REGION_BASE = f'/{GEO_DATA}/{USREGION}'
STATE_BASE = f'/{GEO_DATA}/{USSTATE}'
UN_REGION_BASE = f'/{GEO_DATA}/{UN_REGION}'
UN_SUBREGION_BASE = f'/{GEO_DATA}/{UNSUBREGION}'

GEO_ITEMS = [
    # {
    #     URL: AMI_BASE,
    #     KEY: AMIS,
    #     RETURN: LIST,
    # },
    {
        URL: CENSUS_TRACT_BASE,
        KEY: 'Census Tracts',
        RETURN: MAP,
    },
    {
        URL: MSA_BASE,
        KEY: MSAS,
        RETURN: MAP,
    },
    {
        URL: COUNTY_BASE,
        KEY: USCNTS,
        RETURN: MAP,
    },
    {
        URL: STATE_BASE,
        KEY: USSTATES,
        RETURN: MAP,
    },
    {
        URL: DIVISION_BASE,
        KEY: USDIVISIONS,
        RETURN: MAP,
    },
    {
        URL: REGION_BASE,
        KEY: USREGIONS,
        RETURN: MAP,
    },
    {
        URL: CAN_PROV_BASE,
        KEY: CAN_PROVS,
        RETURN: MAP,
    },
    {
        URL: CAN_REGION_BASE,
        KEY: CAN_REGIONS,
        RETURN: MAP,
    },
    {
        URL: UN_REGION_BASE,
        KEY: UNREGIONS,
        RETURN: MAP,
    },
    {
        URL: UN_SUBREGION_BASE,
        KEY: UNSUBREGIONS,
        RETURN: MAP,
    },
    {
        URL: COUNTRY_BASE,
        KEY: COUNTRIES,
        RETURN: MAP,
    },
]

MENUS = {
    GEO_DATA: Menu(GEO_TITLE, GEO_ITEMS)
}


def get_menu(menu_name):
    try:
        return MENUS[menu_name]
    except KeyError:
        return NOT_FOUND


@api.route('/<menu_name>')
class Menus(Resource):
    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.NOT_FOUND.value, 'Not Found')
    def get(self, menu_name):
        """
        Get a menu based upon an agreed menu name.
        """
        menu = get_menu(menu_name)
        if menu == NOT_FOUND:
            raise wz.NotFound(f'{menu_name=} not found')
        else:
            return menu.to_json()


def main():
    menu = Menu('Menu test', TEST_MENU_ITEMS)
    print(f'{menu.to_json()=}')


if __name__ == '__main__':
    main()
