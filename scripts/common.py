import csv
import os
import subprocess
import sys
import time
from collections import namedtuple
from http.client import OK
from pathlib import Path
from typing import Optional

from common.html_out import (
    download, metadata, html_doc, page_head, body,
    link, dropdown_div, drop_button, drop_items
)
from source.constants import SUB_PROC_RESP_SEP
from source.converters.converters import convert
from source.data_set import DataSet

HEAD = 'head'
LOGO = 'logo'
MENU = 'menu'
DOWNLOAD = 'download'

OUTPUT_DIR = os.getenv("OUTPUT_DIR", default="./sfa/covid_unemp")
SOURCE_DIR = os.getenv("SOURCE_DIR", default="./source")
SCRIPTS_DIR = os.getenv("SCRIPTS_DIR", default=".")
DATA_DIR = os.getenv("DATA_DIR", default="../data")
HTML_TEMPLATES = os.getenv("HTML_TEMPLATES", default="./sfa/templates")
STATE_FILE = sys.argv[1]

MAX_RETRY = 4


def get_state_file():
    """
    Gets the state file.

    Uses file name given in command line arguments, unless none is provided,
    then we use a default.
    """
    state_file = Path(DATA_DIR) / STATE_FILE
    if len(sys.argv) >= 2:
        print(list(Path(DATA_DIR).iterdir()))
        state_file = Path(DATA_DIR) / sys.argv[1]

    return state_file


State = namedtuple('State', ['abbr', 'full_nm', 'fips'])


def get_states():
    state_file = get_state_file()
    print(state_file.absolute())
    csv_reader = csv.reader(state_file.open())
    states = []
    for row in csv_reader:
        states.append(
            State(abbr=row[0], full_nm=row[1], fips=row[2])
        )
    return states


def fetch_retry(env) -> Optional[DataSet]:
    """
    Tries to fetch the DataSet for the state. If that fetch fails, wait, then
    try again. Each subsequent call, up to the max number of retries, we wait
    longer.
    """
    n = 0
    while not (ds := _fetch(env)):
        if (n := n + 1) > MAX_RETRY:
            return None

        time.sleep(_sleep_period(n))

    return ds


def _sleep_period(n):
    return n ** 2 + 4


def _fetch(env) -> Optional[DataSet]:
    """
    Fetches for a state and writes html file.
    """
    source_dir = Path(SOURCE_DIR)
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


def write_state(ds, state):
    incl_text = _get_includes()
    _write_state_fmt(ds, incl_text, state, 'html')
    _write_state_fmt(ds, incl_text, state, 'csv')


def _write_state_fmt(ds, incl_text, state, fmt):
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


def _write_index(title, states):
    """
    Writes HTML page with a menu of states to choose from.
    """
    incl_text = _get_includes()

    head = metadata(incl_text[HEAD])
    body = _make_index_body(title, incl_text[LOGO], incl_text[MENU], states)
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


def _make_index_body(title, logo, menu, states):
    body_str = logo
    body_str += menu
    body_str += page_head(title)
    body_str += _state_links(states)
    body_str = body(body_str)
    return body_str


def _state_links(states):
    # Set up pick list of states.
    state_links = ''
    for state in states:
        state_links += link(state.full_nm, f'{state.abbr}.html')
    return dropdown_div(drop_button('Choose State') + drop_items(state_links))