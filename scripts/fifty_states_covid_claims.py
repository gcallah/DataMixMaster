import os
import subprocess
from http.client import OK
from pathlib import Path

from source.common import SUB_PROC_RESP_SEP
from source.converters.converters import convert
from source.data_set import DataSet
from time import sleep

SOURCE_DIR = os.getenv("SOURCE_DIR", default="./source")
OUTPUT_DIR = os.getenv("OUTPUT_DIR", default="./output")
DATA_DIR = os.getenv("DATA_DIR", default="./data")


def main():
    source_dir = Path(SOURCE_DIR)

    states = _get_states()
    for state in states:
        env = _get_env(state)
        result = subprocess.run([source_dir / 'proc_req.py'],
                                stdout=subprocess.PIPE,
                                env=env,
                                text=True)

        http_code, content = result.stdout.split(SUB_PROC_RESP_SEP)
        if int(http_code) != OK:
            return

        ds = DataSet.from_json(content)

        f_ds = convert(ds=ds,
                       fmt='html',
                       page=True)

        output_dir = Path('scripts') / 'output'
        if not os.path.isdir(output_dir):
            os.mkdir(output_dir)

        output_file = output_dir / f'{state}_output.html'
        output_file.write_text(f_ds)

        # slow down API calls so we don't hit API rate limits
        sleep(2)


def _get_env(state):
    env = os.environ.copy()
    env['state'] = state
    env['series_id'] = f'{state}ICLAIMS'
    env['SPEC_FILE_NM'] = 'covid_jobless_claims.yaml'
    return env


def _get_states():
    states_file = Path(DATA_DIR) / 'states.txt'
    txt = states_file.read_text()
    states = txt.split('\n')
    states.remove('')
    return states


if __name__ == '__main__':
    main()
