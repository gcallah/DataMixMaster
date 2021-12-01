# Copyright © 2021 API MixMaster LLC. All rights reserved.
"""
For fetching DataSets that don't require much special support.
"""
import json
import os
import pathlib

import dashboards.scripts.page_gen as pg
import converters.ptml_conv as pconv
from dashboards.scripts.page_gen import fetch_retry, write_ds

PROJ_DIR = os.getenv("PROJ_DIR", default=".")


def main():
    env = _get_env()
    ds = fetch_retry(env)
    if pg.OUT_FILE in env:
        write_ds(ds, nm=env[pg.OUT_FILE])
    if pg.OUT_FILES in env:
        print(f'{_get_outfiles(env)=}')
        write_ds(
            ds,
            outfiles=_get_outfiles(env),
            includes=get_includes(env),
        )


def _get_outfiles(env):
    return [pathlib.Path(p) for p in env[pg.OUT_FILES].split(',')]


def get_includes(env):
    if pconv.INCLS not in env:
        return None
    return json.loads(env[pconv.INCLS])


def _get_env():
    env = os.environ.copy()
    env['PYTHONPATH'] = PROJ_DIR
    return env


if __name__ == '__main__':
    main()
