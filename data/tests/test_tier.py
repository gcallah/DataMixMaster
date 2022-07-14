import pytest

import data.tier as tr
import data.price as prc

TEST_TIER_ID = 'test_tier_id'
TEST_PRICE_ID = 'test_price_id'
TEST_PAY_PROV_ID = 'test_pay_prov_id'
TEST_TIER_NM = 'test tier name' 

NON_EXTANT_TIER_ID = 'non extant tier'


@pytest.fixture(scope='function')
def tier():
    """
    Tier fixture. Creates a tier, then deletes it after test runs.
    """
    tr.create_tier(TEST_TIER_ID, TEST_PRICE_ID, TEST_PAY_PROV_ID, TEST_TIER_NM)
    yield
    tr.del_tier(TEST_TIER_ID)


@pytest.fixture(scope='function')
def tier_with_price():
    """
    Tier fixture. Creates a tier and a price, then deletes both after the
    test runs.
    """
    tr.create_tier(TEST_TIER_ID, TEST_PRICE_ID, TEST_PAY_PROV_ID, TEST_TIER_NM)
    prc.create_price(TEST_PRICE_ID, prc.TEST_AMT_CENTS, prc.TEST_PAY_PROV_ID)
    yield
    prc.del_price(TEST_PRICE_ID)
    tr.del_tier(TEST_TIER_ID)


def test_fetch_tier(tier):
    assert isinstance(tr.fetch_tier(TEST_TIER_ID), dict)


def test_tier_exists(tier):
    assert tr.tier_exists(TEST_TIER_ID)
    assert not tr.tier_exists(NON_EXTANT_TIER_ID)


def test_del_tier(tier):
    tr.del_tier(TEST_TIER_ID)
    assert not tr.tier_exists(TEST_TIER_ID)


def test_create_price_already_exists(tier):
    ret = tr.create_tier(TEST_TIER_ID, TEST_PRICE_ID, TEST_PAY_PROV_ID, TEST_TIER_NM)
    assert ret == tr.TIER_EXISTS


def test_del_non_extant_tier():
    ret = tr.del_tier(NON_EXTANT_TIER_ID)
    assert ret == tr.TIER_DOESNT_EXIST


def test_fetch_price_by_tier(tier_with_price):
    ret = tr.fetch_price_by_tier(TEST_TIER_ID)
    assert isinstance(ret, dict)
