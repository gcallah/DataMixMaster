from copy import deepcopy

import pytest

import geo_data.un_subregion_query as subqry


@pytest.fixture(scope='function')
def temp_subreg():
    subreg_dict = deepcopy(subqry.TEST_SUBREGION)
    ret = subqry.add(subreg_dict)
    yield ret
    subqry.delete(subqry.TEST_SUBREGION_CODE)


def test_fetch_list(temp_subreg):
    subregs = subqry.fetch_list()
    assert isinstance(subregs, list)
    assert len(subregs) > 0


def test_fetch_dict(temp_subreg):
    subregs = subqry.fetch_dict()
    assert isinstance(subregs, dict)
    assert len(subregs) > 0


def test_fetch_by_region(temp_subreg):
    subregs = subqry.fetch_by_region(subqry.TEST_REGION)
    for subreg in subregs:
        region = subregs[subreg][subqry.UN_REGION]
        assert region == subqry.TEST_REGION


def test_fetch_by_region_no_reg(temp_subreg):
    """
    Making sure we're still returning something even if no region is passed
    """
    subregs = subqry.fetch_by_region(None)
    assert len(subregs) > 0


def test_fetch_by_region_not_there(temp_subreg):
    assert not subqry.fetch_by_region('Not a valid region!')
