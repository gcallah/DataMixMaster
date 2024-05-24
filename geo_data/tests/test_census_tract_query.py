from copy import deepcopy

import pytest

import geo_data.census_tract_query as ctqry


@pytest.fixture(scope='function')
def temp_ct():
    print(f'{ctqry.TEST_CTRACT_CODE=}')
    try:
        ctqry.delete(ctqry.TEST_CTRACT_CODE)
    except ValueError:
        print(f'{ctqry.TEST_CTRACT_CODE} was not in db.')
    ct_dict = deepcopy(ctqry.TEST_CTRACT)
    ret = ctqry.add(ct_dict)
    yield ret
    ctqry.delete(ctqry.TEST_CTRACT_CODE)


def test_fetch_list(temp_ct):
    ctracts = ctqry.fetch_list()
    assert isinstance(ctracts, list)
    assert len(ctracts) > 0


def test_fetch_dict(temp_ct):
    ctracts = ctqry.fetch_dict()
    assert isinstance(ctracts, dict)
    assert len(ctracts) > 0


def test_fetch_by_code(temp_ct):
    ctract = ctqry.fetch_by_code(ctqry.TEST_CTRACT_CODE)
    for fld in ctract:
        assert ctract[fld] == ctqry.TEST_CTRACT[fld]


def test_fetch_by_code_not_there(temp_ct):
    assert ctqry.fetch_by_code('Not a census tract!') is None


def test_fetch_by_county(temp_ct):
    ctracts = ctqry.fetch_by_county(ctqry.TEST_COUNTY_CODE)
    assert isinstance(ctracts, dict)
    assert len(ctracts) > 0


def test_fetch_by_county_not_there(temp_ct):
    ctracts = ctqry.fetch_by_county('Not a county code!')
    assert isinstance(ctracts, dict)
    assert len(ctracts) == 0
