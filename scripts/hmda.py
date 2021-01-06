# Copyright © 2021 API MixMaster LLC. All rights reserved.

import os

from scripts.state_common import (
    State, get_states, fetch_retry, write_state,
    _write_index
)
from source.data_set import DataSet, DATA_DESCR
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

        write_state(ds, state)

        # slow down API calls so we don't hit API rate limits
        time.sleep(5)


def _get_env(state: State):
    env = os.environ.copy()
    env['states'] = state.abbr
    env['SPEC_FILE_NM'] = 'hmda.yaml'
    env['PYTHONPATH'] = PROJ_DIR

    return env


if __name__ == '__main__':
    main()
