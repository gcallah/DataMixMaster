# Copyright © 2021 API MixMaster LLC. All rights reserved.
"""
Tests for parse.py
"""

import os
from pathlib import Path

import pytest

import datasource.freq as frq

import aql.aql_entities as aent
from aql.aql_entities import BEFORE_QUERIES
import aql.parse as prs

AQL_DIR = os.getenv("AQL_DIR", default="aql")
SAMPLES_DIR = "yaml_samples"

TEST_NAME = 'parse test'

TEST_SHIFT = '1D'

VALID_POST_JOIN_DICT = {prs.TITLE: TEST_NAME, prs.SORT: prs.ASC}

GOOD_YAML = """
---
 doe: "a deer, a female deer"
 ray: "a drop of golden sun"
 pi: 3.14159
 xmas: true
 french-hens: 3
 calling-birds:
   - huey
   - dewey
   - louie
   - fred
"""


@pytest.fixture(scope='function')
def valid_specs():
    return [{prs.NAME: 'a', prs.RENAME: 'b'},
            {prs.NAME: 'c', prs.RENAME: 'd'}]


def test_parse_title():
    assert isinstance(prs.parse_title('Gone with My Wind'), aent.Title)


def test_parse_missing_data():
    assert isinstance(prs.parse_missing_data(aent.TEST_MD),
                      aent.MissingData)


def test_parse_start():
    assert isinstance(prs.parse_start('01/01/2000'), aent.Start)


def test_parse_orient():
    assert isinstance(prs.parse_orient(aent.DEF_ORIENT), aent.Orient)


def test_parse_sort1():
    assert isinstance(prs.parse_sort(aent.ASC), aent.Sort)


def test_parse_sort2():
    assert isinstance(prs.parse_sort(aent.DESC), aent.Sort)


def test_parse_sort_bad_order():
    with pytest.raises(ValueError):
        prs.parse_sort('Not a sort order!')


def test_load_yaml():
    assert prs.load_yaml(GOOD_YAML) is not None


def test_parse_post_join_instr():
    """
    We only know we should get *some* AQLObject back from a valid instruction.
    I would like to pick one instruction at random each time we test.
    But the valid parameters would change, so must devise a clever scheme for
    this!
    In the meantime, we'll just use title.
    """
    test_instr = prs.TITLE
    # here's what I'd like to do eventually:
    # test_instr = random.choice([prs.POST_JOIN_INSTR.keys()])
    assert isinstance(prs.parse_post_join_instr(test_instr, TEST_NAME),
                      aent.AQLObject)


def test_parse_post_join_bad_instr():
    """
    Make sure we get a ValueError for bad instructions.
    """
    with pytest.raises(ValueError):
        prs.parse_post_join_instr('Not an instruction!', TEST_NAME)


def test_parse_post_join():
    """
    A collection of post-join instructions should result from
    this parsing.
    """
    pj = prs.parse_post_join(VALID_POST_JOIN_DICT)
    assert isinstance(pj, aent.PostJoin)


def test_bad_parse_post_join():
    """
    A ValueError should result from this parsing.
    """
    with pytest.raises(ValueError):
        prs.parse_post_join({'a': 'very', 'bad': 'dict'})


"""
For many of these subsequent tests, the object constructor checks values,
and our tests of aql_entities checks feeding in bad values.
So here we're really just making sure the code runs.
"""


def test_parse_rename():
    assert isinstance(prs.parse_rename(TEST_NAME), aent.RenameColTI)


def test_parse_format():
    assert isinstance(prs.parse_format(TEST_NAME), aent.FormatColTI)


def test_parse_label():
    assert isinstance(prs.parse_label(TEST_NAME), aent.AQLField)


def test_parse_closed():
    close = prs.sample_valid_close()
    assert isinstance(prs.parse_closed(close), aent.Close)


def test_parse_func():
    func = prs.sample_func()
    assert isinstance(prs.parse_func(func), aent.AQLFunc)


def test_parse_resample_ti():
    """
    Make sure this returns a function.
    """
    func = prs.sample_func()
    resample_ti = prs.parse_resample_ti(prs.VALID_RESAMPLE_FUNC, func)
    assert resample_ti.is_callable()


def test_parse_resample():
    resamples = {prs.LABEL: 'Some label'}
    assert isinstance(prs.parse_resample(resamples),
                      aent.ResampleColTI)


def test_parse_type():
    good_type = aent.sample_col_type()
    assert isinstance(prs.parse_type(good_type), aent.TypeColTI)


def test_parse_resample_no_resamples():
    with pytest.raises(ValueError):
        prs.parse_resample(None)


def test_parse_name():
    assert isinstance(prs.parse_name("Any string should do."),
                      aent.NameTI)


def test_parse_col_TIs():
    valid_dict = {prs.NAME: 'a', prs.RENAME: 'b'}
    assert isinstance(prs.parse_col_TIs(valid_dict), aent.ColSpec)


def test_parse_col_specs(valid_specs):
    assert isinstance(prs.parse_col_specs(valid_specs), aent.ColSpecs)


def test_parse_col_specs_len(valid_specs):
    assert len(prs.parse_col_specs(valid_specs)) == len(valid_specs)


def test_parse_index_shift():
    """
    We might think up a better way to generate a valid shift for this test.
    """
    assert isinstance(prs.parse_index_shift(TEST_SHIFT), aent.IndexShift)


def test_parse_index_spec():
    """
    This section only has one valid instruction.
    """
    valid_specs = {aent.SHIFT: TEST_SHIFT}
    assert isinstance(prs.parse_index_spec(valid_specs), aent.IndexSpec)


def test_parse_source_id():
    """
    The input is a string with no (current) constraints.
    """
    assert isinstance(prs.parse_source_id('TEST_API_ID'), aent.SourceID)


def test_parse_query_spec():
    """
    A good name and spec should return an AQLQuery.
    """
    assert isinstance(prs.parse_query_spec(prs.TEST_QUERY_SPEC_NM,
                                           prs.TEST_QUERY_SPEC_VAL),
                      aent.SourceID)


def test_bad_parse_query_spec():
    """
    Test for a bad spec name: the dictionary passed won't matter.
    """
    with pytest.raises(ValueError):
        prs.parse_query_spec('A naughty spec name!', {})


def test_empty_parse_query_sect():
    with pytest.raises(ValueError):
        prs.parse_query_sect({})


def test_parse_query_sect():
    assert isinstance(prs.parse_query_sect(prs.TEST_QUERY_SECT),
                      aent.AQLQuery)


def test_parse_queries():
    assert isinstance(prs.parse_queries(prs.TEST_QUERIES_SECT),
                      aent.AQLQueries)


def test_empty_parse_queries():
    """
    This should work: an empty query list is OK.
    """
    assert isinstance(prs.parse_queries([]),
                      aent.AQLQueries)


def test_bad_parse_queries():
    with pytest.raises(TypeError):
        prs.parse_queries('Bad argument!')


"""
Again, aql constructors should catch bad input here:
"""


def test_parse_origin():
    assert isinstance(prs.parse_origin('2020-02-01'), aent.Origin)


def test_parse_freq():
    assert isinstance(prs.parse_freq(aent.VALID_FREQ), aent.Freq)


def test_parse_rpt_param():
    """
    All valid report params are instances of AQLField.
    """
    assert isinstance(prs.parse_rpt_param(prs.FREQ, aent.VALID_FREQ),
                      aent.AQLField)


def test_bad_parse_rpt_param():
    """
    A valid param must appear in prs.RPT_PARAMS.
    """
    with pytest.raises(ValueError):
        # second param does not matter if name is bad.
        prs.parse_rpt_param('An invalid name!', aent.VALID_FREQ)


def test_empty_parse_before_queries():
    """
    An empty section here is A-OK!
    """
    assert isinstance(prs.parse_before_queries({}), aent.AQLDict)


def test_full_parse_before_queries():
    """
    Test that we can parse a before-queries section that has
    all the fields we support.
    """
    assert isinstance(prs.parse_before_queries(prs.ALL_BEFORE_QUERIES),
                      aent.AQLDict)


def test_unknown_before_queries_field():
    """
    Test that we raise an error if before-queries section has a key we
    don't support.
    """
    section = dict(freq=frq.WEEKLY, origin='2020-02-01',
                   unknown='whoops')
    with pytest.raises(ValueError):
        prs.parse_before_queries(section)


def test_replace_var_w_no_default():
    yaml = '${X}'
    yaml = prs.replace_var_w_no_default(yaml, **{'X': 'Y'})
    assert yaml == 'Y'


def test_replace_var_w_default_var_exists():
    yaml = '${X:Z}'
    yaml = prs.replace_var_w_default(yaml, **{'X': 'Y'})
    assert yaml == 'Y'


def test_replace_var_w_default_var_not_exists():
    yaml = '${X:Z}'
    yaml = prs.replace_var_w_default(yaml, **{})
    assert yaml == 'Z'


def test_load_vars():
    yaml = '${X:Z}${A}'
    yaml = prs.load_vars(yaml, **{'A': 'B'})
    assert yaml == 'ZB'


VALID_YAML = '''
consts:
  &NO_CHANGE null

queries:
  - "id": 15
  - "id": 16
'''


def test_parse_aql():
    assert isinstance(prs.parse_aql(VALID_YAML, **{}), aent.AQLProg)


def test_yaml_samples():
    """
    Parse all yaml sample files to make sure none raise an Exception.
    """
    dir_path = Path(AQL_DIR) / SAMPLES_DIR
    for file in dir_path.glob('*.yaml'):
        prs.parse_aql(file.read_text())
