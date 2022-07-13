import pytest

import data.price as prc

TEST_PRICE_ID = 'test price'
TEST_AMT_CENTS = 20
TEST_PAY_PROV_ID = 'test pay prov id'

NON_EXTANT_PRICE_ID = 'non extant price'


@pytest.fixture(scope='function')
def price():
    """
    Category fixture. Creates a category, then deletes it after test runs.
    """
    prc.create_price(TEST_PRICE_ID, TEST_AMT_CENTS, TEST_PAY_PROV_ID)
    yield
    prc.del_price(TEST_PRICE_ID)


def test_fetch_price(price):
    assert prc.fetch_price(TEST_PRICE_ID) is not None


def test_price_exists(price):
    assert prc.price_exists(TEST_PRICE_ID)
    assert not prc.price_exists(NON_EXTANT_PRICE_ID)


def test_create_price_already_exists(price):
    ret = prc.create_price(TEST_PRICE_ID, TEST_AMT_CENTS, TEST_PAY_PROV_ID)
    assert ret == prc.PRICE_EXISTS


def test_del_price(price):
    prc.del_price(TEST_PRICE_ID)
    assert not prc.price_exists(TEST_PRICE_ID)


def test_del_price_but_no_price():
    ret = prc.del_price(NON_EXTANT_PRICE_ID)
    assert ret == prc.PRICE_DOESNT_EXIST
