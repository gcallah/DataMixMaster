from copy import deepcopy

import pytest

import templates.query as qry

ANY_PHRASE = "any pass phrase will do here we don't really use it!"


@pytest.fixture(scope='function')
def temp_sample():
    try:  # in case some failed test left it hanging on...
        qry.delete(qry.TEST_CODE, ANY_PHRASE)
    except Exception:
        print(f'{qry.TEST_CODE} was not present')
    sample_dict = deepcopy(qry.TEST_SAMPLE)
    ret = qry.add(sample_dict, ANY_PHRASE)
    yield ret
    qry.delete(qry.TEST_CODE, ANY_PHRASE)


def test_fetch_codes(temp_sample):
    codes = qry.fetch_codes()
    assert isinstance(codes, list)
    assert qry.TEST_CODE in codes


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
    assert qry.TEST_CODE in choices


def test_fetch_by_key(temp_sample):
    entry = qry.fetch_by_key(qry.TEST_CODE)
    assert entry[qry.CODE] == qry.TEST_CODE


def test_fetch_by_key_not_there():
    assert qry.fetch_by_key('A Very Unlikely Term') is None
