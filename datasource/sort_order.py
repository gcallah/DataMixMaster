
"""
Mini-module managing sort orders.
"""

# sort orders
ASC = 'asc'
DESC = 'desc'
DEF_ORDER = ASC

# case of orders (AQL seems to need this!)
UPPER = 'U'
LOWER = 'L'


ORDER_MAP = {
    ASC: 'Oldest data first.',
    DESC: 'Newest data first.',
}
VALID_ORDERS = list(ORDER_MAP.keys())


def get_choices():
    return ORDER_MAP


def get_order_code_case():
    return LOWER


def get_valid_orders():
    return VALID_ORDERS


def is_valid(order):
    return order in get_valid_orders()


def get_default():
    return DEF_ORDER


def is_asc(order):
    return order.lower() == ASC
