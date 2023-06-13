import pytest

import geo_data.msa_query as mqry


@pytest.fixture(scope='function')
def temp_msa():
    ret = mqry.add_msa(mqry.TEST_MSA)
    yield ret
    mqry.del_msa(mqry.TEST_FIPS)


def test_fetch_msa_by_fips(temp_msa):
    msa = mqry.fetch_msa_by_fips(mqry.TEST_FIPS)
    assert msa[mqry.FIPS] == mqry.TEST_FIPS


def test_fetch_msas(temp_msa):
    msas = mqry.fetch_msas()
    assert isinstance(mqry.fetch_msas(), list)
    assert len(msas) > 0


def test_fetch_msas_one_state(temp_msa):
    msas = mqry.fetch_msas(mqry.TEST_STATE)
    assert isinstance(msas, list)
    assert len(msas) > 0


def test_fetch_msas_as_dict(temp_msa):
    msas = mqry.fetch_msas_as_dict()
    assert isinstance(msas, dict)
    assert len(msas) > 0


def test_fetch_msas_as_dict_one_state(temp_msa):
    msas = mqry.fetch_msas_as_dict(mqry.TEST_STATE)
    assert isinstance(msas, dict)
    assert len(msas) > 0
