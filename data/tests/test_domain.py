
"""
Tests for domain.py.
"""

import pytest
import random

import data.domain as dom

BAD_DOMAIN = "BAD DOMAIN!!!!"


def get_valid_domain():
    doms = dom.get_valid_domains()
    return doms[0]


@pytest.fixture
def valid_domain():
    return get_valid_domain()


@pytest.fixture
def domain():
    return dom.Domain(get_valid_domain())


def test_domain_init(valid_domain):
    ret = dom.Domain(valid_domain)
    assert isinstance(ret, dom.Domain)


def test_domain_bad_init():
    with pytest.raises(ValueError):
        dom.Domain(BAD_DOMAIN)


def test_domain_eq(domain):
    assert domain == dom.Domain(get_valid_domain())


def test_domain_len(domain):
    assert len(domain) == len(get_valid_domain())


def test_domain_str(domain):
    assert str(domain) == get_valid_domain()


def test_domain_repr(domain):
    assert repr(domain) == get_valid_domain()


def test_domain_hash(domain):
    assert hash(domain) == hash(get_valid_domain())


def test_domain_to_json(domain):
    assert domain.to_json() == get_valid_domain()


def test_get_domain_map():
    dom_map = dom.get_domain_map()
    assert isinstance(dom_map, dict)
    for domain in dom_map:
        assert dom.is_valid_domain(domain)


def test_get_valid_domains():
    """
    The return should be a list, and we always should have at least
    one valid type.
    """
    doms = dom.get_valid_domains()
    assert(isinstance(doms, list))
    assert(len(doms) > 0)


def test_is_valid_domain():
    assert(dom.is_valid_domain(BAD_DOMAIN) is False)
    good_domain = random.choice(dom.get_valid_domains())
    assert(dom.is_valid_domain(good_domain) is True)
