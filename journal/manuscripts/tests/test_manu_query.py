from copy import deepcopy

import pytest

import journal.manuscripts.query as qry

def add_test_sub():
    try:  # in case some failed test left it hanging on...
        qry.delete(qry.TEST_CODE)
    except Exception:
        print(f'{qry.TEST_CODE} was not present')
    sample_dict = deepcopy(qry.TEST_MANU)
    return qry.add(sample_dict)


@pytest.fixture(scope='function')
def temp_sample():
    ret = add_test_sub()
    yield ret
    qry.delete(qry.TEST_CODE)


def test_add():
    add_test_sub()
    assert qry.is_valid(qry.TEST_CODE)
    qry.delete(qry.TEST_CODE)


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


# def test_get_choices(temp_sample):
#     choices = qry.get_choices()
#     assert qry.TEST_CODE in choices
