# Copyright © 2021 API MixMaster LLC. All rights reserved.

import os

from dashboards.scripts.sfa.state_common import (
    State, get_states, _write_index
)
import dashboards.scripts.page_gen as pg
from dashboards.scripts.page_gen import write_ds, fetch_retry
import time

PROJ_DIR = os.getenv("PROJ_DIR", default=".")

NEW_NAME = "new_name"


def main():
    """
    Read a states file. There is a default file in our DATA_DIR.
    But you can pass a file (in this dir) in from command line for testing.
    Then process each state to produce covid versus unemployment tables.
    """
    states = get_states()

    _write_index("HMDA by State, Sex, and Race", states)

    for state in states:
        env = _get_env(state)
        ds = fetch_retry(env)
        if not ds:
            print(f'ERROR fetching HDMA dataset for {state.full_nm}:'
                  f'Exceeded maximum number of retries.')
            continue

        write_ds(ds, nm=state.abbr)

        # slow down API calls so we don't hit API rate limits
        time.sleep(5)


def _get_env(state: State):
    env = os.environ.copy()
    env['states'] = state.abbr
    env[pg.AQL_FILE_NM] = 'hmda.yaml'
    env['PYTHONPATH'] = PROJ_DIR

    return env


if __name__ == '__main__':
    main()
