import os

from scripts.sfa_common import fetch_retry, write_ds

PROJ_DIR = os.getenv("PROJ_DIR", default=".")


def main():
    ds = fetch_retry(_get_env())
    write_ds(ds, 'drtscilm')


def _get_env():
    env = os.environ.copy()
    env['API_IDS'] = '42'
    env['PYTHONPATH'] = PROJ_DIR
    return env


if __name__ == '__main__':
    main()
