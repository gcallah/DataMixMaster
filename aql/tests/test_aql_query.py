from unittest.mock import patch

import pytest

from test_common.patch_locs import CAT_EXISTS

import report.data_set as ds

import aql.aql_entities as aent
import aql.aql_query as aqry
import api_data.api_query as adata_qry
from api_data.api_query import TEST_API_DATA, TEST_API_FLDS, TEST_API_ID

API_QUERY_LOC = 'api_data.api_query'

TEST_SHIFT = '1D'

def test_source_id_init():
    assert isinstance(aqry.SourceID('Some API ID'), aqry.SourceID)


# @pytest.mark.skip('Need to be able to construct a fake cache')
@patch.object(adata_qry.APICollection, '__init__', adata_qry.APICollection.test_init)
@patch(CAT_EXISTS, return_value=True)
@patch('api_data.api_query.get_data_source_data', return_value=TEST_API_DATA,
       autospec=True)
def test_source_id_exec_good_id(mock_source_data, mock_cat_exists):
    """
    We should get a DataSet back!
    """
    src_id = aqry.SourceID(TEST_API_ID)
    assert isinstance(src_id.exec(), ds.DataSet)
    # assert False


@patch(f'{API_QUERY_LOC}.fetch_obj_by_key', return_value=None,
       autospec=True)
def test_source_id_exec_bad_id(mock_get_data_source):
    src_id = aqry.SourceID('Surely this is a bad ID')
    with pytest.raises(NotImplementedError):
        src_id.exec()


def test_aql_query_init():
    assert isinstance(aqry.AQLQuery({aqry.ID: 'Some API ID'}), aqry.AQLQuery)


def test_aql_query_init_bad_comp():
    with pytest.raises(ValueError):
        aqry.AQLQuery({})  # Missing ID!


def test_aql_queries_init():
    queries = [aqry.AQLQuery({aqry.ID: 'Some API ID'})]
    assert isinstance(aqry.AQLQueries(queries), aqry.AQLQueries)


def test_aql_queries_init_bad_comp():
    with pytest.raises(TypeError):
        aqry.AQLQueries(['Not a valid query'])


def test_parse_query_spec():
    """
    A good name and spec should return a SourceID.
    Query: why a source ID?
    """
    assert isinstance(aqry.parse_query_spec(aqry.TEST_QUERY_SPEC_NM,
                                           aqry.TEST_QUERY_SPEC_VAL),
                      aqry.SourceID)


def test_bad_parse_query_spec():
    """
    Test for a bad spec name: the dictionary passed won't matter.
    """
    with pytest.raises(ValueError):
        aqry.parse_query_spec('A naughty spec name!', {})


def test_empty_parse_query_sect():
    with pytest.raises(ValueError):
        aqry.parse_query_sect({})


def test_parse_query_sect():
    assert isinstance(aqry.parse_query_sect(aqry.TEST_QUERY_SECT),
                      aqry.AQLQuery)


def test_parse_queries():
    assert isinstance(aqry.parse_queries(aqry.TEST_QUERIES_SECT),
                      aqry.AQLQueries)


def test_empty_parse_queries():
    """
    This should work: an empty query list is OK.
    """
    assert isinstance(aqry.parse_queries([]),
                      aqry.AQLQueries)


def test_bad_parse_queries():
    with pytest.raises(TypeError):
        aqry.parse_queries('Bad argument!')


def test_parse_source_id():
    """
    The input is a string with no (current) constraints.
    """
    assert isinstance(aqry.parse_source_id('TEST_API_ID'), aqry.SourceID)


def test_parse_index_shift():
    """
    We might think up a better way to generate a valid shift for this test.
    """
    assert isinstance(aqry.parse_index_shift(TEST_SHIFT), aent.IndexShift)


def test_parse_index_spec():
    """
    This section only has one valid instruction.
    """
    valid_specs = {aent.SHIFT: TEST_SHIFT}
    assert isinstance(aqry.parse_index_spec(valid_specs), aent.IndexSpec)
