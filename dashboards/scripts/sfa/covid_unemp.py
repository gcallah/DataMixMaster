# Copyright © 2020 API MixMaster LLC. All rights reserved.

import os

from dashboards.scripts.sfa.state_common import (
    State, get_states
)
import dashboards.scripts.page_gen as pg
import pathlib
from dashboards.scripts.page_gen import write_ds, fetch_retry
from dashboards.scripts.standard import get_includes
from report.data_set import DataSet
from datasource.col import DATA_DESCR
import time


PROJ_DIR = os.getenv("PROJ_DIR", default=".")
OUT_DIR = pathlib.Path(os.getenv("OUT_DIR", f'{PROJ_DIR}/dashboards/sfa'))
PTML_DIR = pathlib.Path(os.getenv(
    "PTML_DIR", default=f"{OUT_DIR.absolute()}/html_src"
))

NEW_NAME = "new_name"

# The following structure serves one purpose: to add
# custom data description in the Data Set's footnotes.
STATE_COL_INFO = {
    'new_case': {
        NEW_NAME: "New Covid Cases",
        DATA_DESCR: "Sum of cases each week. Each week ends on Saturday."
    },
    'new_death': {
        NEW_NAME: "New Covid Deaths",
        DATA_DESCR: "Sum of cases each week. Each week ends on Saturday."
    },
    'value': {
        NEW_NAME: "Initial Jobless Claims",
        DATA_DESCR: "unmodified"
    },
    'bg_posts': {
        NEW_NAME: "Percent Change in Job Postings Compared to Jan 2020",
        DATA_DESCR: "Dates shifted forward one day."
    }
}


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
            print(f'ERROR fetching for {state.full_nm}:'
                  f'Exceeded maximum number of retries.')
            continue
        ds = _set_custom_footnotes(ds, STATE_COL_INFO)
        write_ds(ds,
                 outfiles=_get_outfiles(env),
                 includes=get_includes(env))
        # slow down API calls so we don't hit API rate limits
        time.sleep(5)


def _set_custom_footnotes(ds: DataSet, state_col_info):
    for c, info in state_col_info.items():
        col = ds.get_col_by_nm(info[NEW_NAME])
        data_descr = info[DATA_DESCR]
        if data_descr:
            col.footnotes[DATA_DESCR] = data_descr
    return ds


def _get_env(state: State):
    env = os.environ.copy()
    env['state'] = state.abbr
    env['FULL_STATE'] = state.full_nm
    env['STATE_ABBR'] = state.abbr
    env[pg.OUT_FILES] = f'{PTML_DIR}/covid_unemp_{state.abbr}.ptml,'
    f'{OUT_DIR}/covid_unemp_{state.abbr}.csv'
    env['FIPS'] = state.fips
    env['series_id'] = f'{state.abbr}ICLAIMS'
    env[pg.AQL_FILE_NM] = 'covid_jobless_claims.yaml'
    env['PYTHONPATH'] = PROJ_DIR
    for col_nm in STATE_COL_INFO:
        env[col_nm] = STATE_COL_INFO[col_nm][NEW_NAME]
    return env


def _get_outfiles(env):
    return [pathlib.Path(p) for p in env[pg.OUT_FILES].split(',')]


if __name__ == '__main__':
    main()
