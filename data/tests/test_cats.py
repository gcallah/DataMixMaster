"""
This module tests our code for managing users.
"""

import os
import random

import data.cats as cats

USE_MONGO = os.environ.get('USE_MONGO', False)


def test_fetch_cats():
    if USE_MONGO:
        categories = cats.fetch_cats()
        assert(isinstance(categories, list))
        assert(len(categories) > 0)


def test_fetch_cats_as_dict():
    if USE_MONGO:
        categories = cats.fetch_cats_as_dict()
        assert(isinstance(categories, dict))
        assert(len(categories) > 0)
