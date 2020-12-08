
import logging
import os
import subprocess
import sys
from http.client import OK
from pathlib import Path
from flask import Response, make_response, Request

from source.common import SUB_PROC_RESP_SEP
from source.converters.converters import convert
from source.data_set import DataSet
from source.exceptions import UnknownDataSetFormatException

logger = logging.getLogger(__name__)
SOURCE_DIR = os.getenv('SOURCE_DIR', default=Path(__file__).parent.absolute())


def handle_fetch_req(request: Request):
    """

    """
    if request.method == 'GET':
        api_ids = request.args.get('api_ids')
        spec_file_nm = request.args.get('spec')
        fmt = request.args.get('fmt', 'json')
        title = request.args.get('title')
        spec_str = None
        page = _is_true(request.args.get('page', 'true').lower())
    elif request.method == 'POST':
        api_ids = request.json.get('api_ids')
        fmt = request.json.get('fmt', 'json')
        title = request.json.get('title')
        spec_file_nm = None
        spec_str = request.json.get('spec')
        page = _is_true(request.args.get('page', 'true').lower())
    else:
        raise Exception()

    source_dir = Path(SOURCE_DIR)
    logger.info(f'source_dir {source_dir}')
    env = _set_env(api_ids=api_ids,
                   spec_file_nm=spec_file_nm,
                   spec_str=spec_str)

    logger.info(f'cwd {os.getcwd()}')

    paths = "\n".join(sys.path)
    logger.info(f'sys.path {paths}')

    result = subprocess.run([source_dir / 'proc_req.py'],
                            stdout=subprocess.PIPE,
                            env=env,
                            text=True)

    logger.info(f'stdout: {result.stdout}')
    logger.info(f'stderr: {result.stderr}')

    http_code, content = result.stdout.split(SUB_PROC_RESP_SEP)
    if int(http_code) != OK:
        return content, int(http_code)

    ds = DataSet.from_json(content)
    return _fmt_ds_resp(ds, fmt, page, title)


def _set_env(api_ids=None, spec_file_nm=None, spec_str=None):

    env = os.environ.copy()
    if api_ids is not None:
        env['API_IDS'] = str(api_ids)

    if spec_file_nm is not None:
        env['SPEC_FILE_NM'] = str(spec_file_nm)

    if spec_str is not None:
        env['SPEC_STR'] = spec_str

    env['PYTHONPATH'] = ':'.join(sys.path)

    return env


def _is_true(s: str):
    return s.lower() == 'true'


def _fmt_ds_resp(ds: DataSet,
                 fmt: str,
                 page: bool,
                 title: str = None) -> Response:
    """
    Returns DataSet in Flask Response according to the prescribed format.
    """
    if title is not None:
        ds.name = title

    f_ds = convert(ds=ds,
                   fmt=fmt,
                   page=page)

    resp = make_response(f_ds)
    if fmt == 'json':
        return resp

    elif fmt == 'csv':
        resp.mimetype = 'text/csv'
        resp.headers['Content-Disposition'] = \
            f'attachment; filename={ds.name}.csv'
        return resp

    elif fmt == 'html':
        resp.mimetype = 'text/html'
        return resp

    else:
        raise UnknownDataSetFormatException(f"Unknown DataSet format: {fmt}")
