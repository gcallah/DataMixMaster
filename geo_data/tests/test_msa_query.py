import pytest

import geo_data.msa_query as mqry


@pytest.fixture(scope='function')
def temp_msa():
    ret = mqry.add(mqry.TEST_MSA)
    yield ret
    mqry.delete(mqry.TEST_FIPS)


def test_fetch_by_code(temp_msa):
    msa = mqry.fetch_by_code(mqry.TEST_FIPS)
    assert msa[mqry.FIPS] == mqry.TEST_FIPS


def test_fetch_by_code_not_there(temp_msa):
    assert mqry.fetch_by_code('Not an MSA code!') is None


def test_fetch_list(temp_msa):
    msas = mqry.fetch_list()
    assert isinstance(msas, list)
    assert len(msas) > 0


def test_fetch_by_state(temp_msa):
    pass
    # msas = mqry.fetch_msas(mqry.TEST_STATE)
    # assert isinstance(msas, list)
    # assert len(msas) > 0


def test_fetch_dict(temp_msa):
    msas = mqry.fetch_dict()
    assert isinstance(msas, dict)
    assert len(msas) > 0


def test_fetch_dict_one_state(temp_msa):
    pass
    # msas = mqry.fetch_dict(mqry.TEST_STATE)
    # assert isinstance(msas, dict)
    # assert len(msas) > 0
