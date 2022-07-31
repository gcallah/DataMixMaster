
import pytest

import aql.aql_query as aqry


def test_aql_query_init_bad_comp():
    with pytest.raises(ValueError):
        aqry.AQLQuery('Query name', {})  # Missing ID!

