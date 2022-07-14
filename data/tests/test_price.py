import pytest

import data.price as prc


@pytest.fixture(scope='function')
def price():
    """
    Category fixture. Creates a category, then deletes it after test runs.
    """
    prc.create_price(prc.TEST_PRICE_ID, prc.TEST_AMT_CENTS, prc.TEST_PAY_PROV_ID)
    yield
    prc.del_price(prc.TEST_PRICE_ID)


def test_fetch_price(price):
    assert prc.fetch_price(prc.TEST_PRICE_ID) is not None


def test_price_exists(price):
    assert prc.price_exists(prc.TEST_PRICE_ID)
    assert not prc.price_exists(prc.NON_EXTANT_PRICE_ID)


def test_create_price_already_exists(price):
    ret = prc.create_price(prc.TEST_PRICE_ID, prc.TEST_AMT_CENTS, prc.TEST_PAY_PROV_ID)
    assert ret == prc.PRICE_EXISTS


def test_del_price(price):
    prc.del_price(prc.TEST_PRICE_ID)
    assert not prc.price_exists(prc.TEST_PRICE_ID)


def test_del_price_but_no_price():
    ret = prc.del_price(prc.NON_EXTANT_PRICE_ID)
    assert ret == prc.PRICE_DOESNT_EXIST
