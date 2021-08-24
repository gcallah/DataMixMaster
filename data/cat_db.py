# Copyright 2021 API Mixmaster LLC.
"""
Code to deal with our category database.
"""
import json
import pathlib
import os

DATA_DIR = pathlib.Path(os.getenv('DATA_DIR', '.'))
CAT_DB = 'categories.json'
CAT_PATH = DATA_DIR / CAT_DB


def get_cats():
    with open(CAT_PATH, 'r') as fh:
        return json.load(fh)
