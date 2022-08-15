import pytest

import aql.aql_entities as aent
import aql.before_queries as bqry


def test_origin_init():
    assert isinstance(bqry.Origin('01/01/2020'), bqry.Origin)


def test_origin_bad_init():
    with pytest.raises(ValueError):
        bqry.Origin('66/66/2020')


def test_freq_init():
    """
    We COULD test against all valid freqs here... but I think better
    that is tested elsewhere.
    """
    assert isinstance(bqry.Freq(bqry.VALID_FREQ), bqry.Freq)


def test_freq_bad_init():
    with pytest.raises(ValueError):
        bqry.Freq('Not a valid freq!')


def test_before_queries_init():
    assert isinstance(bqry.BeforeQueries(bqry.ALL_BEFORE_QUERIES),
                      bqry.BeforeQueries)


def test_before_queries_bad_init():
    with pytest.raises(ValueError):
        bqry.BeforeQueries({'not': 'valid', 'before': 'queries'})


def test_empty_parse_before_queries():
    """
    An empty section here is A-OK!
    """
    assert isinstance(bqry.parse_before_queries({}), bqry.BeforeQueries)


def test_full_parse_before_queries():
    """
    Test that we can parse a before-queries section that has
    all the fields we support.
    """
    assert isinstance(bqry.parse_before_queries(bqry.ALL_BEFORE_QUERIES),
                      bqry.BeforeQueries)


def test_unknown_before_queries_field():
    """
    Test that we raise an error if before-queries section has a key we
    don't support.
    """
    section = dict(unknown='whoops')
    with pytest.raises(ValueError):
        bqry.parse_before_queries(section)


def test_parse_origin():
    assert isinstance(bqry.parse_origin('2020-02-01'), bqry.Origin)


def test_parse_freq():
    assert isinstance(bqry.parse_freq(bqry.VALID_FREQ), bqry.Freq)


def test_parse_rpt_param():
    """
    All valid report params are instances of AQLField.
    """
    assert isinstance(bqry.parse_rpt_param(bqry.FREQ, bqry.VALID_FREQ),
                      aent.AQLField)


def test_bad_parse_rpt_param():
    """
    A valid param must appear in bqry.RPT_PARAMS.
    """
    with pytest.raises(ValueError):
        # second param does not matter if name is bad.
        bqry.parse_rpt_param('An invalid name!', bqry.VALID_FREQ)
