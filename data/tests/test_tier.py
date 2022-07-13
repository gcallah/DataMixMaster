import pytest

import data.tier as tr

TEST_TIER_ID = 'test_tier_id'
TEST_PRICE_ID = 'test_price_id'
TEST_PAY_PROV_ID = 'test_pay_prov_id'
TEST_TIER_NM = 'test tier name' 

NON_EXTANT_PRICE_ID = 'non extant price'


@pytest.fixture(scope='function')
def tier():
    """
    Category fixture. Creates a category, then deletes it after test runs.
    """
    tr.create_tier(TEST_TIER_ID, TEST_PRICE_ID, TEST_PAY_PROV_ID, TEST_TIER_NM)
    yield
    # tr.del_tier(TEST_PRICE_ID)


def test_fetch_price(tier):
    assert tr.fetch_tier(TEST_TIER_ID) is not None
