"""
Test module for our caching functions.
"""
import data.caching as cach


TEST_DICT_LISTS = {
    'key1': {
        'fld1': ['val1', 'val2'],
    },
    'key2': {
        'fld1': ['val3', 'val4'],
    },
}

TEST_DICT_VALS = {
    'key1': {
        'fld1': 'val1',
    },
    'key2': {
        'fld1': 'val3',
    },
}


def test_fetch_by_fld_val():
    res = cach.fetch_by_fld_val('fld1', 'val1',
                                TEST_DICT_VALS)
    assert 'key1' in res
    assert 'key2' not in res


def test_fetch_by_fld_val_list():
    res = cach.fetch_by_fld_val('fld1', 'val1',
                                TEST_DICT_LISTS,
                                test_membership=True)
    assert 'key1' in res
    assert 'key2' not in res


TEST_LIST = [
    {'key_nm': 'key1', 'val_nm': 'val1', 'some_other_fld': 'some_val'},
    {'key_nm': 'key2', 'val_nm': 'val2', 'some_other_fld': 'some_val'},
]


def test_get_choices():
    choices = cach.get_choices(TEST_LIST, 'key_nm', 'val_nm')
    assert isinstance(choices, dict)
    assert choices['key1'] == 'val1'
    assert choices['key2'] == 'val2'
