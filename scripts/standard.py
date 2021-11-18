# Copyright © 2021 API MixMaster LLC. All rights reserved.
"""
For fetching DataSets that don't require much special support.
"""
import os

import scripts.page_gen as pg
from scripts.page_gen import fetch_retry, write_ds

PROJ_DIR = os.getenv("PROJ_DIR", default=".")


def main():
    env = _get_env()
    ds = fetch_retry(env)
    write_ds(ds, nm=env[pg.OUT_FILE])


def _get_env():
    env = os.environ.copy()
    env['PYTHONPATH'] = PROJ_DIR
    return env


if __name__ == '__main__':
    main()
