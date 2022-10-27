# Copyright © 2021 API MixMaster LLC. All rights reserved.

import os
import pathlib

from dashboards.scripts.standard import get_includes
from dashboards.scripts.sfa.state_common import (
    State, get_states
)
import dashboards.scripts.page_gen as pg
from dashboards.scripts.page_gen import write_ds, fetch_retry
import time

PROJ_DIR = os.getenv("PROJ_DIR", default=".")
OUT_DIR = pathlib.Path(os.getenv("OUT_DIR"))
PTML_DIR = pathlib.Path(os.getenv(
    "PTML_DIR", default=f"{OUT_DIR.absolute()}/html_src"
))

NEW_NAME = "new_name"


def main():
    """
    Read a states file. There is a default file in our DATA_DIR.
    But you can pass a file (in this dir) in from command line for testing.
    Then process each state to produce covid versus unemployment tables.
    """
    states = get_states()

    for state in states:
        env = _get_env(state)
        ds = fetch_retry(env)
        if not ds:
            print(f'ERROR fetching HDMA dataset for {state.full_nm}:'
                  f'Exceeded maximum number of retries.')
            continue

        write_ds(ds,
                 outfiles=_get_outfiles(env),
                 includes=get_includes(env))

        # slow down API calls so we don't hit API rate limits
        time.sleep(5)


def _get_env(state: State):
    env = os.environ.copy()
    env['states'] = state.abbr
    env[pg.OUT_FILES] = ','.join(
        [f'{PTML_DIR}/hmda_{state.abbr}.ptml',
         f'{OUT_DIR}/hmda_{state.abbr}.csv']
    )
    env[pg.AQL_FILE_NM] = 'hmda.yaml'
    env['PYTHONPATH'] = PROJ_DIR

    return env


def _get_outfiles(env):
    return [pathlib.Path(p) for p in env[pg.OUT_FILES].split(',')]


if __name__ == '__main__':
    main()
