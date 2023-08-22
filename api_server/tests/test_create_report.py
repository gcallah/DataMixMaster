from copy import deepcopy

import pytest

from report.data_set import TEST_DS1

import api_server.create_report as crpt


@pytest.fixture(scope='function')
def a_dset():
    # We deepcopy it so our changes don't effect the original.
    return deepcopy(TEST_DS1)
