"""
Test module for our caching functions.
"""
import data.query as qry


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


def test_regex_search():
    res = qry.regex_search('fld1', 'val1', TEST_DICT_VALS)
    assert 'key1' in res
    assert 'key2' not in res


def test_regex_search_diff_case():
    res = qry.regex_search('fld1', 'VAL1', TEST_DICT_VALS)
    assert 'key1' in res
    assert 'key2' not in res


def test_regex_search_partial_match():
    res = qry.regex_search('fld1', '1', TEST_DICT_VALS)
    assert 'key1' in res
    assert 'key2' not in res


def test_regex_search_no_match():
    assert len(qry.regex_search('fld1', 'Not in the data!', TEST_DICT_VALS)) == 0


def test_fetch_by_fld_val():
    res = qry.fetch_by_fld_val('fld1', 'val1',
                                TEST_DICT_VALS)
    assert 'key1' in res
    assert 'key2' not in res


def test_fetch_by_fld_val_list():
    res = qry.fetch_by_fld_val('fld1', 'val1',
                                TEST_DICT_LISTS,
                                test_membership=True)
    assert 'key1' in res
    assert 'key2' not in res


def test_get_fld():
    assert qry.get_fld(TEST_DICT_VALS, 'key1', 'fld1') == 'val1'


def test_get_fld_not_there():
    assert qry.get_fld(TEST_DICT_VALS, 'key1', 'Not a field name') is None


TEST_LIST = [
    {'key_nm': 'key1', 'val_nm': 'val1', 'some_other_fld': 'some_val'},
    {'key_nm': 'key2', 'val_nm': 'val2', 'some_other_fld': 'some_val'},
]


def test_get_choices():
    choices = qry.get_choices(TEST_LIST, 'key_nm', 'val_nm')
    assert isinstance(choices, dict)
    assert choices['key1'] == 'val1'
    assert choices['key2'] == 'val2'


def test_list_to_dict():
    recs = [
        {'x': 17, 'y': 18},
        {'x': 19, 'y': 20},
    ]
    new_dict = qry.list_to_dict('x', recs, del_key=True)
    assert new_dict[17] == {'y': 18}
    assert new_dict[19] == {'y': 20}


def test_list_to_dict_keep_key():
    recs = [
        {'x': 17, 'y': 18},
        {'x': 19, 'y': 20},
    ]
    new_dict = qry.list_to_dict('x', recs, del_key=False)
    assert new_dict[17] == {'x': 17, 'y': 18}
    assert new_dict[19] == {'x': 19, 'y': 20}
