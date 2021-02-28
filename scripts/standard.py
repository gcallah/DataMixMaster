# Copyright © 2021 API MixMaster LLC. All rights reserved.
"""
For fetching DataSets that don't require much special support.
"""
import os

from scripts.sfa_common import fetch_retry, write_ds

PROJ_DIR = os.getenv("PROJ_DIR", default=".")


def main():
    env = _get_env()
    ds = fetch_retry(env)
    write_ds(ds, env['file_nm'])


def _get_env():
    env = os.environ.copy()
    env['PYTHONPATH'] = PROJ_DIR
    return env


if __name__ == '__main__':
    main()
