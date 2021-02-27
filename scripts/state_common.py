import csv
import os
import sys
from collections import namedtuple
from pathlib import Path

from common.html_out import (
    metadata, html_doc, page_head, body,
    link, dropdown_div, drop_button, drop_items
)
from scripts.sfa_common import get_includes, HEAD, LOGO, MENU

OUTPUT_DIR = os.getenv("OUTPUT_DIR")
SOURCE_DIR = os.getenv("SOURCE_DIR", default="./source")
SCRIPTS_DIR = os.getenv("SCRIPTS_DIR", default=".")
DATA_DIR = os.getenv("DATA_DIR", default="data")
STATE_FILE = sys.argv[1]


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
    csv_reader = csv.reader(state_file.open())
    states = []
    for row in csv_reader:
        states.append(
            State(abbr=row[0], full_nm=row[1], fips=row[2])
        )
    return states


def _write_index(title, states):
    """
    Writes HTML page with a menu of states to choose from.
    """
    incl_text = get_includes()
    head = metadata(incl_text[HEAD])
    body_ = _make_index_body(title, incl_text[LOGO], incl_text[MENU], states)
    html = html_doc(head + body_)
    output_dir = Path(OUTPUT_DIR)
    try:
        output_dir.mkdir()
    except FileExistsError:
        pass
    output_file = output_dir / 'index.html'
    output_file.write_text(html)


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