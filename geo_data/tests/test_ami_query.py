import pytest

import geo_data.ami_fields as aflds
import geo_data.ami_query as aqry

TEST_YEAR = 2018
TEST_FIPS = '99999'
TEST_STATE = 'CT'
TEST_AMI = 23423


@pytest.fixture(scope='function')
def temp_ami():
    ret = aqry.create_ami(TEST_YEAR, TEST_FIPS, TEST_STATE, TEST_AMI)
    yield ret
    aqry.del_ami(TEST_YEAR, TEST_FIPS)


def test_get_ami(temp_ami):
    assert aqry.get_ami(TEST_YEAR, TEST_FIPS) == TEST_AMI


def test_fetch_amis(temp_ami):
    amis = aqry.fetch_amis()
    assert isinstance(amis, list)
    assert len(amis) > 0


def test_fetch_amis_as_dict(temp_ami):
    amis = aqry.fetch_amis_as_dict()
    assert isinstance(amis, dict)
    assert len(amis) > 0
    for _id in amis:
        assert aflds.DB_ID in amis[_id]
