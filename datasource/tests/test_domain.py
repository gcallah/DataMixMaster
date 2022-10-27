
"""
Tests for domain.py.
"""

import pytest
import random

import datasource.domain as dom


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
    # We'd better hope "BAD DOMAIN!!!!" is never a valid domain!
    assert(dom.is_valid_domain("BAD DOMAIN!!!!") is False)
    good_domain = random.choice(dom.get_valid_domains())
    assert(dom.is_valid_domain(good_domain) is True)
