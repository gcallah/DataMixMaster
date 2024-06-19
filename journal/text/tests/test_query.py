from copy import deepcopy

import pytest

import journal.text.query as qry


@pytest.fixture(scope='function')
def temp_text():
    text_dict = deepcopy(qry.TEST_TEXT)
    ret = qry.add(text_dict)
    print(f'{ret=}')
    yield ret
    qry.delete(ret)


def test_fetch_codes(temp_text):
    codes = qry.fetch_codes()
    assert isinstance(codes, list)


def test_fetch_list(temp_text):
    texts = qry.fetch_list()
    assert isinstance(texts, list)
    assert len(texts) > 0


def test_fetch_dict(temp_text):
    texts = qry.fetch_dict()
    assert isinstance(texts, dict)
    assert len(texts) > 0


def test_get_choices(temp_text):
    choices = qry.get_choices()
    assert isinstance(choices, dict)
