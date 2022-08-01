
import pytest

import report.data_set as ds

import aql.aql_query as aqry

STABLE_TEST_API = 'KOUKOU_TEST_API'  # cause it's our own


def test_source_id_init():
    assert isinstance(aqry.SourceID('Some API ID'), aqry.SourceID)


def test_source_id_exec_good_id():
    """
    We should get a DataSet back!
    """
    src_id = aqry.SourceID(STABLE_TEST_API)
    assert isinstance(src_id.exec(), ds.DataSet)


def test_source_id_exec_bad_id():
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
