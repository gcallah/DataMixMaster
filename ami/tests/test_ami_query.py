import pytest

import ami.ami_query as ami

TEST_YEAR = 2018
TEST_FIPS = '99999'
TEST_STATE = 'CT'
TEST_AMI = 23423


@pytest.fixture(scope='function')
def temp_ami():
    ret = ami.create_ami(TEST_YEAR, TEST_FIPS, TEST_STATE, TEST_AMI)
    yield ret
    ami.del_ami(TEST_YEAR, TEST_FIPS)


def test_fetch_ami(temp_ami):
    assert ami.fetch_ami(TEST_YEAR, TEST_FIPS) == TEST_AMI


def test_fetch_amis(temp_ami):
    amis = ami.fetch_amis()
    assert isinstance(amis, list)
    assert len(amis) > 0
