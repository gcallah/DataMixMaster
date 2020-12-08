import os
import csv
import subprocess
import sys
from http.client import OK
from pathlib import Path

from common.html_out import tag_wrap, dropdown_div, link, drop_button
from common.html_out import page_head, drop_items
from source.common import SUB_PROC_RESP_SEP
from source.converters.converters import convert
from source.data_set import DataSet
from time import sleep


PROJ_DIR = os.getenv("PROJ_DIR", default=".")
SOURCE_DIR = os.getenv("SOURCE_DIR", default="./source")
OUTPUT_DIR = os.getenv("OUTPUT_DIR", default="./sfa/covid_unemp")
DATA_DIR = os.getenv("DATA_DIR", default="./data")
HTML_TEMPLATES = os.getenv("HTML_TEMPLATES", default="./sfa/templates")

STATE_FILE = sys.argv[1]


def main():
    """
    Read a states file. There is a default file in our DATA_DIR.
    But you can pass a file (in this dir) in from command line for testing.
    Then process each state to produce covid versus unemployment tables.
    """
    state_file = Path(DATA_DIR) / STATE_FILE
    if len(sys.argv) >= 2:
        print(list(Path('scripts').iterdir()))
        state_file = Path('scripts') / sys.argv[1]
    states = _get_states(state_file)

    write_index(states)
    for state_code, state in states:
        fetch_for_state(state_code, state)


def fetch_for_state(state_code, full_state):
    source_dir = Path(SOURCE_DIR)
    env = _get_env(state_code, full_state)
    result = subprocess.run([source_dir / 'proc_req.py'],
                            stdout=subprocess.PIPE,
                            env=env,
                            text=True)

    print(f'stdout: {result.stdout}')
    print(f'stderr: {result.stderr}')

    http_code, content = result.stdout.split(SUB_PROC_RESP_SEP)

    if int(http_code) != OK:
        return

    ds = DataSet.from_json(content)
    incl_text = get_includes(HTML_TEMPLATES)
    f_ds = convert(ds=ds,
                   fmt='html',
                   page=True,
                   head=incl_text["head"],
                   logo=incl_text["logo"],
                   menu=incl_text["menu"])

    output_dir = Path(OUTPUT_DIR)
    if not os.path.isdir(output_dir):
        os.mkdir(output_dir)

    output_file = output_dir / f'{state_code}.html'
    output_file.write_text(f_ds)

    # slow down API calls so we don't hit API rate limits
    sleep(2)


def write_index(states):
    incl_text = get_includes(HTML_TEMPLATES)

    head = tag_wrap('head', incl_text["head"])
    body = _make_body(incl_text["logo"], incl_text["menu"], states)
    html = tag_wrap('html', head + body)

    output_file = Path(OUTPUT_DIR) / 'index.html'
    output_file.write_text(html)


def get_includes(path):
    """
    Read in all of our includes... this should go in html_out
    eventually!
    Return the text of all of them in dict.
    """
    incl_path = Path(path)
    head_path = incl_path / 'head.txt'
    logo_path = incl_path / 'logo.txt'
    menu_path = incl_path / 'menu.txt'

    incl_texts = dict()
    incl_texts["head"] = '\n' + head_path.read_text() + '\n'
    incl_texts["logo"] = '\n' + logo_path.read_text() + '\n'
    incl_texts["menu"] = '\n' + menu_path.read_text() + '\n'
    return incl_texts


def _make_body(logo, menu, states):
    body = logo
    body += menu
    body += page_head("Covid and Unemployment Data by State")
    body += _state_links(states)
    body = tag_wrap('body', body)
    return body


def _state_links(states):
    # Set up pick list of states.
    state_links = ''
    for state in states:
        state_links += link(state[1], f'{state[0]}.html')
    return dropdown_div(drop_button('Choose State') + drop_items(state_links))


def _get_env(state_code, full_state):
    env = os.environ.copy()
    env['state'] = state_code
    env['full_state'] = full_state
    env['series_id'] = f'{state_code}ICLAIMS'
    env['SPEC_FILE_NM'] = 'covid_jobless_claims.yaml'
    env['PYTHONPATH'] = PROJ_DIR
    return env


def _get_states(state_file):
    csv_reader = csv.reader(state_file.open())
    states = []
    for row in csv_reader:
        states.append((row[0], row[1]))
    return states


if __name__ == '__main__':
    main()
