
"""
Tests for sort_orders.py.
"""

import datasource.sort_order as sord


def test_get_choices():
    for order in sord.get_choices():
        assert sord.is_valid(order)


def test_get_default():
    assert sord.is_valid(sord.get_default())


def test_get_valid_orders():
    for order in sord.get_valid_orders():
        assert sord.is_valid(order)
