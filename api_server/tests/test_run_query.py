from copy import deepcopy

import pytest

import api_server.run_query as rq

from report.data_set import TEST_DS1


@pytest.fixture(scope='function')
def a_dset():
    # We deepcopy it so our changes don't effect the original.
    return deepcopy(TEST_DS1)
