# Copyright © 2020 API MixMaster LLC. All rights reserved.

import pytest

from api_server.proc_req import _get_query_str, SPEC_FILE_NM


def test_open_non_existent_spec_file():
    """
    Test that we correctly handle a FileNotFoundError when opening a Spec file.
    """
    params = {SPEC_FILE_NM: "hi i don't exist"}
    with pytest.raises(FileNotFoundError):
        _get_query_str(params)
