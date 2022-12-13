import pytest

import datasource.sources.intrinio_source as isrc


def test_good_isrc_init():
    new_is = isrc.IntrinSource(isrc.GOOD_INTRIN_JSON)
    assert isinstance(new_is, isrc.IntrinSource)


def test_bad_isrc_no_series_id():
    bad_intrin_json = isrc.GOOD_INTRIN_JSON.copy()
    del bad_intrin_json[isrc.TICKER]
    with pytest.raises(KeyError):
        new_is = isrc.IntrinSource(bad_intrin_json)
