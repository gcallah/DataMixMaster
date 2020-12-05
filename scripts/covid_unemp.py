import os
import csv
import subprocess
import sys
from http.client import OK
from pathlib import Path


# Kludge: Breaking PEP8's recommendation to have imports precede other
# python statements to work with PythonAnywhere's scheduled tasks.
PROJ_DIR = '/home/sfadashboard/APIMixMaster'
os.chdir(PROJ_DIR)
sys.path.insert(0, PROJ_DIR)


from source.common import SUB_PROC_RESP_SEP  # noqa
from source.converters.converters import convert  # noqa
from source.data_set import DataSet  # noqa
from time import sleep  # noqa


os.environ['DATA_DIR'] = f'{PROJ_DIR}/data'
os.environ['API_DATA'] = os.environ['DATA_DIR'] + '/APIs.json'
os.environ['JOIN_SPECS_DIR'] = f'{PROJ_DIR}/join_specs'
os.environ['SOURCE_DIR'] = f'{PROJ_DIR}/source'
os.environ['OUTPUT_DIR'] = f'{PROJ_DIR}/sfa/covid_unemp'
os.environ['CSS_DIR'] = f'/static/css'
os.environ['HTML_TEMPLATES'] = f'{PROJ_DIR}/sfa/templates'


SOURCE_DIR = os.getenv("SOURCE_DIR", default="./source")
OUTPUT_DIR = os.getenv("OUTPUT_DIR", default="./sfa/covid_unemp")
DATA_DIR = os.getenv("DATA_DIR", default="./data")
CSS_DIR = os.getenv("CSS_DIR", default="./static/css")
HTML_TEMPLATES = os.getenv("HTML_TEMPLATES", default="./sfa/templates")


def main():
    states = _get_states()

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

    head_path = Path(HTML_TEMPLATES) / 'head.txt'
    logo_path = Path(HTML_TEMPLATES) / 'logo.txt'
    menu_path = Path(HTML_TEMPLATES) / 'menu.txt'

    f_ds = convert(ds=ds,
                   fmt='html',
                   page=True,
                   head=head_path.read_text(),
                   logo=logo_path.read_text(),
                   menu=menu_path.read_text())

    output_dir = Path(OUTPUT_DIR)
    if not os.path.isdir(output_dir):
        os.mkdir(output_dir)

    output_file = output_dir / f'{state_code}.html'
    output_file.write_text(f_ds)

    # slow down API calls so we don't hit API rate limits
    sleep(2)


def write_index(states):
    head_path = Path(HTML_TEMPLATES) / 'head.txt'
    logo_path = Path(HTML_TEMPLATES) / 'logo.txt'
    menu_path = Path(HTML_TEMPLATES) / 'menu.txt'

    head = _tag('head', head_path.read_text())
    body = _make_body(logo_path, menu_path, states)
    html = _tag('html', head + body)

    output_file = Path(OUTPUT_DIR) / 'index.html'
    output_file.write_text(html)


def _make_body(logo_path, menu_path, states):
    body = logo_path.read_text()
    body += menu_path.read_text()
    body += _tag('h1', "Covid and Unemployment Data by State")
    body += _state_links(states)
    body = _tag('body', body)
    return body


def _state_links(states):
    button = _tag('button', 'State Menu', attributes={'class': 'dropbtn'})

    state_links = ''
    for state in states:
        state_links += _tag('a', states[1], attributes={'href': state[0]})

    dropdown = _tag('div',
                    state_links,
                    attributes={'class': 'dropdown-content'})

    return _tag('div', button + dropdown, attributes={'class': 'dropdown'})


def _get_env(state_code, full_state):
    env = os.environ.copy()
    env['state'] = state_code
    env['full_state'] = full_state
    env['series_id'] = f'{state_code}ICLAIMS'
    env['SPEC_FILE_NM'] = 'covid_jobless_claims.yaml'
    env['PYTHONPATH'] = PROJ_DIR
    return env


def _get_states():
    states_file = Path(DATA_DIR) / 'states.csv'
    csv_reader = csv.reader(states_file.open())

    states = []
    for row in csv_reader:
        states.append((row[0], row[1]))

    return states


def _tag(tag, txt, attributes: dict = None):
    """
    Surrounds txt with a tag.
    """
    if not attributes:
        return f'<{tag}>{txt}</{tag}>'

    attributes_str = ''
    for k, v in attributes.items():
        attributes_str += f'{k}="{v}" '
    attributes_str.strip()

    return f'<{tag} {attributes_str}>{txt}</{tag}>'


if __name__ == '__main__':
    main()
