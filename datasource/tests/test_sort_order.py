
"""
Tests for sort_orders.py.
"""

import datasource.sort_order as sord


def test_get_order_map():
    for order in sord.get_order_map():
        assert sord.is_valid_order(order)


def test_get_def_order():
    assert sord.is_valid_order(sord.get_def_order())


def test_get_valid_orders():
    for order in sord.get_valid_orders():
        assert sord.is_valid_order(order)
