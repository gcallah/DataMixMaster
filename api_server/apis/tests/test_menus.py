"""
Test suite for our menu utility.
"""

from copy import deepcopy

import pytest

from common.utils import is_valid_json

import api_server.apis.menus as mnu

TEST_TITLE = 'Title'


@pytest.fixture(scope='function')
def menu_items():
    return deepcopy(mnu.TEST_MENU_ITEMS)


@pytest.fixture(scope='function')
def a_menu():
    menu_items = deepcopy(mnu.TEST_MENU_ITEMS)
    return mnu.Menu(TEST_TITLE, menu_items)


def test_init_menu(menu_items):
    assert isinstance(mnu.Menu(TEST_TITLE, menu_items),
                      mnu.Menu)


def test_init_menu_bad_title(menu_items):
    with pytest.raises(TypeError):
        mnu.Menu(7, menu_items)  # 7: anything not a string!


def test_init_menu_no_url(menu_items):
    with pytest.raises(ValueError):
        del menu_items[0][mnu.URL]
        mnu.Menu(TEST_TITLE, menu_items)


def test_init_menu_no_key(menu_items):
    with pytest.raises(ValueError):
        del menu_items[0][mnu.KEY]
        mnu.Menu(TEST_TITLE, menu_items)


def test_to_json(a_menu):
    assert is_valid_json(a_menu.to_json())


def test_get_menu():
    assert isinstance(mnu.get_menu(mnu.MISC_DATA),
                      mnu.Menu)


def test_get_menu_bad_name():
    assert mnu.get_menu('Not a menu name') == mnu.NOT_FOUND
