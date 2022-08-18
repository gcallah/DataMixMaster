# Copyright © 2020 API MixMaster LLC. All rights reserved.

import pytest

import api_server.proc_req as preq

# for now I am duping this: we should find it a single home!
KOUKOU_API = 'KOUKOU_TEST_API'


def test_add_params():
    """
    If we add a param to tree, the tree should contain param!
    """
    tree = preq.create_tree()
    params = {preq.FREQ: '1M'}
    preq.add_params(tree, params)
    assert tree.contains(preq.FREQ)


def test_read_aql_file_no_file_name():
    """
    Should return None if passed no file name.
    """
    assert preq.read_aql_file('') is None


def test_read_aql_file_bad_path():
    """
    Should return None if passed no file name.
    """
    with pytest.raises(FileNotFoundError):
        preq.read_aql_file('SomeFile', 'ABadPath')


def test_read_aql_file():
    assert isinstance(preq.read_aql_file('simple.yaml', 'tests'),
                      str)
