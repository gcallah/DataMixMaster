# Copyright © 2020 API MixMaster LLC. All rights reserved.

import os
import csv
import subprocess
import sys
from collections import namedtuple
from http.client import OK
from pathlib import Path
from typing import Optional

from common.html_out import (
    dropdown_div, link, drop_button, body, download
)
from common.html_out import page_head, drop_items, metadata, html_doc
from source.constants import SUB_PROC_RESP_SEP
from source.converters.converters import convert
from source.data_set import DataSet, DATA_DESCR
import time

HEAD = 'head'
LOGO = 'logo'
MENU = 'menu'
DOWNLOAD = 'download'

SCRIPTS_DIR = os.getenv("SCRIPTS_DIR", default=".")
PROJ_DIR = os.getenv("PROJ_DIR", default=".")
SOURCE_DIR = os.getenv("SOURCE_DIR", default="./source")
OUTPUT_DIR = os.getenv("OUTPUT_DIR", default="./sfa/covid_unemp")
DATA_DIR = os.getenv("DATA_DIR", default="./data")
HTML_TEMPLATES = os.getenv("HTML_TEMPLATES", default="./sfa/templates")

STATE_FILE = sys.argv[1]

NEW_NAME = "new_name"

MAX_RETRY = 4

# The following structure serves one purpose: to add
# custom data description in the Data Set's footnotes.
STATE_COL_INFO = {
    'new_case': {
        NEW_NAME: "Covid Cases",
        DATA_DESCR: "Sum of data points in the last week, ending Saturday."
    },
    'new_death': {
        NEW_NAME: "Covid Deaths",
        DATA_DESCR: "Sum of data points in the last week, ending Saturday."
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

State = namedtuple('State', ['abbr', 'full_nm', 'fips'])

def main():
    """
    Read a states file. There is a default file in our DATA_DIR.
    But you can pass a file (in this dir) in from command line for testing.
    Then process each state to produce covid versus unemployment tables.
    """
    state_file = _get_state_file()

    states = _get_states(state_file)

    _write_index(states)

    for state in states:
        ds = _fetch_retry(state)
        if not ds:
            continue

        _write(ds, state)

        # slow down API calls so we don't hit API rate limits
        time.sleep(5)


def _get_state_file():
    """
    Gets the state file.

    Uses file name given in command line arguments, unless none is provided,
    then we use a default.
    """
    state_file = Path(DATA_DIR) / STATE_FILE
    if len(sys.argv) >= 2:
        print(list(Path(SCRIPTS_DIR).iterdir()))
        state_file = Path(SCRIPTS_DIR) / sys.argv[1]

    return state_file


def _fetch_retry(state) -> Optional[DataSet]:
    """
    Tries to fetch the DataSet for the state. If that fetch fails, wait, then
    try again. Each subsequent call, up to the max number of retries, we wait
    longer.
    """
    ds = _fetch(state)
    n = 1
    while not ds:
        if n > MAX_RETRY:
            print(f'ERROR fetching for {state.full_nm}:'
                  f'Exceeded maximum number of retries.')
            return None

        time.sleep(_sleep_period(n))

        ds = _fetch(state)
        n += 1

    return ds


def _sleep_period(n):
    return n ** 2 + 4


def _fetch(state) -> Optional[DataSet]:
    """
    Fetches for a state and writes html file.
    """
    source_dir = Path(SOURCE_DIR)
    env = _get_env(state)
    result = subprocess.run([source_dir / 'proc_req.py'],
                            stdout=subprocess.PIPE,
                            env=env,
                            text=True)

    print(f'stdout: {result.stdout}')
    print(f'stderr: {result.stderr}')

    try:
        http_code, content = result.stdout.split(SUB_PROC_RESP_SEP)
    except ValueError:
        return None

    if int(http_code) != OK:
        return None

    return DataSet.from_json(content)


def _write(ds, state):
    incl_text = _get_includes()
    ds = _set_custom_footnotes(ds, STATE_COL_INFO)
    _write_state(ds, incl_text, state, 'html')
    _write_state(ds, incl_text, state, 'csv')


def _write_state(ds, incl_text, state, fmt):
    output_dir = Path(OUTPUT_DIR)
    output_file = output_dir / f'{state.abbr}.{fmt}'

    f_ds = convert(ds=ds,
                   fmt=fmt,
                   page=True,
                   head=incl_text[HEAD],
                   logo=incl_text[LOGO],
                   menu=incl_text[MENU],
                   download_btn=download('Download CSV', f'{state.abbr}.csv'))

    if not os.path.isdir(output_dir):
        os.mkdir(output_dir)

    output_file.write_text(f_ds)


def _set_custom_footnotes(ds: DataSet, state_col_info):
    for c, info in state_col_info.items():
        col = ds.get_col(info[NEW_NAME])
        data_descr = info[DATA_DESCR]
        if data_descr:
            col.footnotes[DATA_DESCR] = data_descr

    return ds


def _write_index(states):
    """
    Writes HTML page with a menu of states to choose from.
    """
    incl_text = _get_includes()

    head = metadata(incl_text[HEAD])
    body = _make_body(incl_text[LOGO], incl_text[MENU], states)
    html = html_doc(head + body)

    output_file = Path(OUTPUT_DIR) / 'index.html'
    output_file.write_text(html)


def _get_includes():
    """
    Read in all of our includes... this should go in html_out
    eventually!
    Return the text of all of them in dict.
    """
    incl_path = Path(HTML_TEMPLATES)
    head_path = incl_path / 'head.txt'
    logo_path = incl_path / 'logo.txt'
    menu_path = incl_path / 'menu.txt'

    incl_texts = dict()
    incl_texts[HEAD] = '\n' + head_path.read_text() + '\n'
    incl_texts[LOGO] = '\n' + logo_path.read_text() + '\n'
    incl_texts[MENU] = '\n' + menu_path.read_text() + '\n'
    return incl_texts


def _make_body(logo, menu, states):
    body_str = logo
    body_str += menu
    body_str += page_head("Covid and Unemployment Data by State")
    body_str += _state_links(states)
    body_str = body(body_str)
    return body_str


def _state_links(states):
    # Set up pick list of states.
    state_links = ''
    for state in states:
        state_links += link(state.full_nm, f'{state.abbr}.html')
    return dropdown_div(drop_button('Choose State') + drop_items(state_links))


def _get_env(state: State):
    env = os.environ.copy()
    env['state'] = state.abbr
    env['full_state'] = state.full_nm
    env['FIPS'] = state.fips
    env['series_id'] = f'{state.abbr}ICLAIMS'
    env['SPEC_FILE_NM'] = 'covid_jobless_claims.yaml'
    env['PYTHONPATH'] = PROJ_DIR

    for col_nm in STATE_COL_INFO:
        env[col_nm] = STATE_COL_INFO[col_nm][NEW_NAME]

    return env


def _get_states(state_file):
    csv_reader = csv.reader(state_file.open())
    states = []
    for row in csv_reader:
        states.append(
            State(abbr=row[0], full_nm=row[1], fips=row[2])
        )
    return states


if __name__ == '__main__':
    main()
