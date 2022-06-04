
"""
Mini-module managing sort orders.
"""

# sort orders
ASC = 'asc'
DESC = 'desc'
DEF_ORDER = DESC

VALID_ORDERS = [ASC, DESC]

# case of orders (AQL seems to need this!)
UPPER = 'U'
LOWER = 'L'


def get_order_code_case():
    return LOWER


def get_valid_orders():
    return VALID_ORDERS


def is_valid_order(order):
    return order in get_valid_orders()


def get_def_order():
    return DEF_ORDER


def is_asc(order):
    return order.lower() == ASC
