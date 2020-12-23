# Copyright © 2020 API MixMaster LLC. All rights reserved.

import logging
import os
import subprocess
import sys
from http.client import OK
from pathlib import Path
from typing import Tuple

from flask import Response, make_response, Request

from source.constants import SUB_PROC_RESP_SEP
from source.converters.converters import convert
from source.data_set import DataSet
from source.exceptions import (
    UnknownDataSetFormatException, MethodNotAllowed,
    UnknownSubprocessException
)
from source.str_helpers import is_true

logger = logging.getLogger(__name__)
SOURCE_DIR = os.getenv('SOURCE_DIR', default=Path(__file__).parent.absolute())

API_IDS = 'api_ids'
FMT = 'fmt'
PAGE = 'page'
TITLE = 'title'
SPEC_FILE_NM = 'spec_file_nm'
SPEC_STR = 'spec_str'


def handle_fetch_req(request: Request):
    """
    Handle requests for /fetch_data.
    """
    args = _get_args(request)

    content, http_code = _run_subprocess(args)

    return _make_response(content, http_code, args)


def _get_args(request) -> dict:
    """
    Gets the relevant args from the request.

    If the request method is GET, we get the args from the url parameters.
    If the request method is POST, we get the args from the request body.
    """
    if request.method == 'GET':
        args = request.args.to_dict()

    elif request.method == 'POST':
        args = request.json

    else:
        raise MethodNotAllowed(f"Method {request.method} not allowed.")

    return args


def _make_response(content, http_code, args):
    """
    Returns flask response as either tuple (content, http_code) or as a
    Response object.
    """
    if http_code != OK:
        return content, http_code

    ds = DataSet.from_json(content)
    return _fmt_ds_resp(ds,
                        fmt=args.get(FMT, 'json'),
                        page=is_true(args.get(PAGE, 'true')),
                        title=args.get(TITLE))


def _run_subprocess(args) -> Tuple[str, int]:
    """
    Fetches the requested data in a subprocess.
    """
    env = _get_subproc_env(api_ids=args.get(API_IDS),
                           spec_file_nm=args.get(SPEC_FILE_NM),
                           spec_str=args.get(SPEC_STR))

    source_dir = Path(SOURCE_DIR)
    result = subprocess.run([source_dir / 'proc_req.py'],
                            stdout=subprocess.PIPE,
                            env=env,
                            text=True)

    logger.info(f'stdout: {result.stdout}')
    logger.info(f'stderr: {result.stderr}')

    try:
        http_code, content = result.stdout.split(SUB_PROC_RESP_SEP)
    except ValueError:
        raise UnknownSubprocessException(result.stderr)

    return content, int(http_code)


def _get_subproc_env(api_ids=None, spec_file_nm=None, spec_str=None):
    """
    Returns dict with env for subprocess to run on.
    """

    env = os.environ.copy()
    if api_ids is not None:
        env['API_IDS'] = str(api_ids)

    if spec_file_nm is not None:
        env['SPEC_FILE_NM'] = str(spec_file_nm)

    if spec_str is not None:
        env['SPEC_STR'] = spec_str

    env['PYTHONPATH'] = ':'.join(sys.path)

    return env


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
