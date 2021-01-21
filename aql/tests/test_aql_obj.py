# Copyright © 2021 API MixMaster LLC. All rights reserved.

import pytest

from aql.aql_obj import AQLObj


def test_init_mere_AQLObj():
    """
    Test init AQLObj with no arguments.
    """
    aql = AQLObj()
    with pytest.raises(NotImplementedError):
        aql.exec()
