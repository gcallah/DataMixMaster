"""
Tests the subscription package interface.
"""

import http.client as http_client
import pytest

import subscription.interface as iface


@pytest.mark.skip("Test is not yet properly mocked")
def test_setup_redirect_to_pay_prov():
    """
    Assert that we redirect to our payment provider's checkout page.
    """
    ret = iface.setup_redirect_to_pay_prov(
        {
            iface.USER_EMAIL: 'test@test.com',
            iface.TIER_ABBR: 'abbr',
        }
    )
    assert ret.code == http_client.SEE_OTHER
