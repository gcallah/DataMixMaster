from copy import deepcopy

import pytest

import templates.templ_query as qry


@pytest.fixture(scope='function')
def temp_sample():
    sample_dict = deepcopy(qry.TEST_SAMPLE)
    ret = qry.add(sample_dict)
    yield ret
    qry.delete(qry.TEST_SAMPLE_CODE)


def test_fetch_codes(temp_sample):
    codes = qry.fetch_codes()
    assert isinstance(codes, list)
    assert qry.TEST_SAMPLE_CODE in codes


def test_fetch_list(temp_sample):
    samples = qry.fetch_list()
    assert isinstance(samples, list)
    assert len(samples) > 0


def test_fetch_dict(temp_sample):
    samples = qry.fetch_dict()
    assert isinstance(samples, dict)
    assert len(samples) > 0


def test_get_choices(temp_sample):
    choices = qry.get_choices()
    assert qry.TEST_SAMPLE_CODE in choices
