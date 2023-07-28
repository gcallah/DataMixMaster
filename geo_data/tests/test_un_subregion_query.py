from copy import deepcopy

import pytest

import geo_data.un_subregion_query as unsrqry


@pytest.fixture(scope='function')
def temp_subreg():
    subreg_dict = deepcopy(unsrqry.TEST_SUBREGION)
    ret = unsrqry.add(subreg_dict)
    yield ret
    unsrqry.delete(unsrqry.TEST_SUBREGION_CODE)


def test_fetch_list(temp_subreg):
    subregs = unsrqry.fetch_list()
    assert isinstance(subregs, list)
    assert len(subregs) > 0


def test_fetch_dict(temp_subreg):
    subregs = unsrqry.fetch_dict()
    assert isinstance(subregs, dict)
    assert len(subregs) > 0

