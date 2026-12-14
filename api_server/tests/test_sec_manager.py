from http.client import (
    NOT_FOUND,
    OK,
    UNAUTHORIZED,
)

from unittest.mock import patch

import api_server.endpoints as ep

from backendcore.common.constants import AUTH
from backendcore.security.sec_manager2 import GOOD_PROTOCOL

from test_common.patch_locs import (
    SEC_MANAGER,
    SEC_MANAGER2,
)

TEST_CLIENT = ep.app.test_client()


# Retrieving a protocol needs a known caller whose auth key the
# manage_protocols protocol permits to READ.
FETCH_ID = 'backendcore.users.query.fetch_id_by_auth_key'
ADMIN = 'admin@example.com'
ADMIN_HDR = {AUTH: 'admin key'}


def test_retrieve_protocol_no_key():
    """
    Is a caller without an auth key refused?
    """
    resp = TEST_CLIENT.get(f'{ep.SEC_MANAGER_RETRIEVE_W_NS}/a_good_protocol')
    assert resp.status_code == UNAUTHORIZED


@patch(f"{SEC_MANAGER2}.fetch_by_key", autospec=True,
       return_value=GOOD_PROTOCOL)
@patch(FETCH_ID, autospec=True, return_value=ADMIN)
@patch(f"{SEC_MANAGER2}.is_permitted", autospec=True, return_value=True)
def test_retrieve_protocol(mock_is_permitted, mock_fetch_id,
                           mock_fetch_by_key):
    """
    Can a permitted caller successfully fetch a protocol?
    """
    resp = TEST_CLIENT.get(f'{ep.SEC_MANAGER_RETRIEVE_W_NS}/a_good_protocol',
                           headers=ADMIN_HDR)
    assert resp.status_code == OK


@patch(f"{SEC_MANAGER2}.fetch_by_key", autospec=True, return_value=None)
@patch(FETCH_ID, autospec=True, return_value=ADMIN)
@patch(f"{SEC_MANAGER2}.is_permitted", autospec=True, return_value=True)
def test_retrieve_protocol_not_there(mock_is_permitted, mock_fetch_id,
                                     mock_fetch_by_key):
    """
    Do we return NOT_FOUND when a permitted caller tries to fetch a
    protocol that does not exist?
    """
    resp = TEST_CLIENT.get(f'{ep.SEC_MANAGER_RETRIEVE_W_NS}/a_bad_protocol',
                           headers=ADMIN_HDR)
    assert resp.status_code == NOT_FOUND


@patch(f"{SEC_MANAGER2}.is_permitted", autospec=True, return_value=True)
def test_security_manager_is_valid_user(mock_is_valid_user):
    url = ep.SEC_MANAGER_IS_PERMITTED_W_NS
    resp = TEST_CLIENT.get(f'{url}/a_protocol/a_action/a_user@test')
    assert resp.status_code == OK
    assert resp.json[ep.IS_PERMITTED]


@patch(f"{SEC_MANAGER2}.is_permitted", autospec=True, return_value=False)
def test_security_manager_is_not_valid_user(mock_is_valid_user):
    url = ep.SEC_MANAGER_IS_PERMITTED_W_NS
    resp = TEST_CLIENT.get(f'{url}/a_protocol/a_action/invalid_user')
    assert resp.status_code == OK
    assert not resp.json[ep.IS_PERMITTED]
