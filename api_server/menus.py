
"""
Manages various menus we serve.
"""
URL = 'url'
KEY = 'key'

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


MISC_DATA = 'misc_data'
MISC_TITLE = 'Miscellaneous Data'
AMIS = 'Area Median Incomes'
USCNTS = 'US Counties'
DMM_DATA = 'DMMData'
GEO_DATA = 'GeoData'
AMI = 'AMI'
USCNT = 'USCounty'
NOT_FOUND = -1

MISC_ITEMS = [
    {
        URL: f'/{DMM_DATA}/{AMI}',
        KEY: AMIS,
    },
    {
        URL: f'/{GEO_DATA}/{USCNT}',
        KEY: USCNTS,
    },
]

MENUS = {
    MISC_DATA: Menu(MISC_TITLE, MISC_ITEMS)
}


def get_menu(menu_name):
    try:
        return MENUS[menu_name]
    except KeyError:
        return NOT_FOUND


def main():
    menu = Menu('Menu test', TEST_MENU_ITEMS)
    print(f'{menu.to_json()=}')


if __name__ == '__main__':
    main()
