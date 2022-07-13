import pytest

import data.price as prc

TEST_PRICE_NM = 'test price'
TEST_AMT_CENTS = 20
TEST_PAY_PROV_ID = 'test pay prov id'

@pytest.fixture(scope='function')
def price():
    """
    Category fixture. Creates a category, then deletes it after test runs.
    """
    prc.create_price(TEST_PRICE_NM, TEST_AMT_CENTS, TEST_PAY_PROV_ID)
    yield
    # TODO: delete price
    # prc.del_price(TEST_PRICE_NM)


def test_fetch_price(price):
    assert prc.fetch_price(TEST_PRICE_NM) is not None


def test_fetch_price(price):
    assert prc.price_exists(TEST_PRICE_NM) is True
    assert prc.price_exists('non extant price') is False
