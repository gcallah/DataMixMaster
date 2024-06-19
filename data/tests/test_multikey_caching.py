from copy import deepcopy

from unittest.mock import patch

import pytest

import data.multikey_caching as mcach

FLD1 = 'fld1'
FLD2 = 'fld2'
VAL1 = 'val1'
VAL2 = 'val2'
VAL3 = 'val3'
VAL4 = 'val4'

REC1 = {
    FLD1: VAL1,
    FLD2: VAL2,
}

DIFF_KEY_VAL = 'A brand new val'
DIFF_REC = {
    FLD1: DIFF_KEY_VAL,
    FLD2: VAL2,
}

TEST_LIST = [
    REC1,
    {
        FLD1: VAL3,
        FLD2: VAL4,
    },
]

TEMP_DB = 'TempDB'
TEMP_COLLECT = 'TempMultiKeyCollection'

TEST_DCOLLECT = mcach.MultiKeyCollection(TEMP_DB,
                                    TEMP_COLLECT,
                                    key_fld=FLD1,
                                    secondary_key_fld=FLD2,
                                    sort_fld=FLD2,
                                   )


@pytest.fixture(scope='function')
def new_dcollect():
    return deepcopy(TEST_DCOLLECT)


@patch('backendcore.data.db_connect.fetch_all', autospec=True,
       return_value=TEST_LIST)
def test_fetch_dict(mock_fetch, new_dcollect):
    ret = new_dcollect.fetch_dict()
    assert isinstance(ret, dict)
    # make sure we are returning a new list, not the cache:
    assert id(ret) != id(new_dcollect.data_dict)
    assert len(ret) == len(TEST_LIST)
    assert (VAL1, VAL2) in ret
    assert (VAL3, VAL4) in ret


@patch('backendcore.data.db_connect.fetch_all', autospec=True,
       return_value=TEST_LIST)
def test_fetch_json(mock_fetch, new_dcollect):
    ret = new_dcollect.fetch_json()
    assert isinstance(ret, dict)
    # make sure we are returning a new list, not the cache:
    # assert id(ret) != id(new_dcollect.data_dict)
    assert len(ret) == len(TEST_LIST)
    assert (VAL1 + VAL2) in ret
    assert (VAL3 + VAL4) in ret


@patch('backendcore.data.db_connect.fetch_all', autospec=True,
       return_value=TEST_LIST)
def test_fetch_by_primary_key(mock_fetch, new_dcollect):
    ret = new_dcollect.fetch_by_primary_key(VAL1)
    assert isinstance(ret, dict)
    assert len(ret) == 1
    assert ret[VAL2] == REC1


@patch('backendcore.data.db_connect.fetch_all', autospec=True,
       return_value=TEST_LIST)
def test_fetch_by_key(mock_fetch, new_dcollect):
    ret = new_dcollect.fetch_by_key(VAL1, VAL2)
    assert isinstance(ret, dict)
    assert ret == REC1


@patch('backendcore.data.db_connect.fetch_all', autospec=True,
       return_value=TEST_LIST)
def test_exists(mock_fetch, new_dcollect):
    ret = new_dcollect.exists(VAL1, VAL2)
    assert isinstance(ret, bool)
    assert ret == True


@patch('backendcore.data.db_connect.fetch_all', autospec=True,
       return_value=TEST_LIST)
def test_exists_false(mock_fetch, new_dcollect):
    ret = new_dcollect.exists(VAL1, 'fakeval')
    assert isinstance(ret, bool)
    assert ret == False


def test_add(new_dcollect):
    """
    Can't mock fetch here.
    """
    new_dcollect.clear_cache()
    new_dcollect.add(DIFF_REC)
    assert new_dcollect.exists(DIFF_KEY_VAL, VAL2)
    new_dcollect.delete(DIFF_KEY_VAL, VAL2)


@patch('backendcore.data.db_connect.fetch_all', autospec=True,
       return_value=TEST_LIST)
def test_add_duplicate(mock_fetch, new_dcollect):
    with pytest.raises(ValueError):
        # REC1 should be in there already.
        new_dcollect.add(REC1)


@patch('backendcore.data.db_connect.fetch_all', autospec=True,
       return_value=TEST_LIST)
def test_delete(mock_fetch, new_dcollect):
    assert new_dcollect.delete(VAL1, VAL2)


@patch('backendcore.data.db_connect.fetch_all', autospec=True,
       return_value=TEST_LIST)
def test_delete_not_there(mock_fetch, new_dcollect):
    with pytest.raises(ValueError):
        new_dcollect.delete('Not an existing key!', 'Also not an existing key')
