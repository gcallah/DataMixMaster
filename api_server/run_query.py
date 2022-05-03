# Copyright 2020 API MixMaster LLC. All rights reserved.

import os
import subprocess
from http.client import OK
from pathlib import Path

from flask import Response, make_response, Request

import common.log as lg
from aql.parse import FREQ
from common.params import API_IDS, API_ID
import report.rpt as rpt
from report.data_set import DataSet, ASC
from exceptions.exceptions import (
    UnknownSubprocessError, SubprocessError
    )
from common.str_utils import is_true
import api_server.api_common as acmn

PROC_REQ_DIR = os.getenv('PROC_REQ_DIR',
                         default=Path(__file__).parent.absolute())

# python executable
PY_EXEC = os.getenv('PY_EXEC', default='python')

# subprocess response from the rest of stdout
RESP_SEP = '|?|'
# and where will it be in the output?
RESP_FLD = 1
# separates parts of subprocess response
FLD_SEP = '|||'

FMT = 'fmt'
PAGE = 'page'
TITLE = 'title'
SPEC_FILE_NM = 'spec_file_nm'
ORIGIN = 'origin'
SORT = 'sort'
FILTER = 'filter'
SPEC_STR = 'spec_str'
STRIP_NAN = 'strip_nan'
NO_FILTER = 'no_filter'

CLIENT_REQ = 'client_req'


def handle_fetch_req(request: Request):
    """
    Handle requests to fetch data.
    """
    args = acmn.get_args(request)
    sort_order = args.get(SORT, ASC)
    env = _create_subproc_env(
        args.get(API_ID),
        args.get(API_IDS),
        args.get(SPEC_FILE_NM),
        args.get(SPEC_STR),
        args.get(FREQ),
        args.get(ORIGIN),
        sort_order,
        args.get(FILTER)
    )
    env[CLIENT_REQ] = 'True'
    dset = fetch(env)
    print(f'{dset=}')
    title = args.get(TITLE)
    if title is not None:
        dset.set_title(args.get(TITLE))
    print("Calling prep for delivery")
    dset.prep_for_delivery(order=sort_order)
    return _fmt_ds_resp(dset,
                        fmt=_get_resp_format(args),
                        page=is_true(args.get(PAGE, 'true')))


def _get_resp_format(args):
    fmt = args.get(FMT, rpt.JSON)
    return fmt


def subproc_fetch(env):
    result = _run_subproc(env)
    print(f'result in subproc_fetch {result=}')
    if result.stderr:
        lg.log_debug(f'Ran subprocess with result:\n{result.stderr}')
    try:
        resp_parts = result.stdout.split(RESP_SEP)
        if len(resp_parts) <= RESP_FLD:
            raise UnknownSubprocessError(f'\n{resp_parts=}')
        response = resp_parts[RESP_FLD]
        http_code, content = response.split(FLD_SEP)
        http_code = int(http_code)
    except ValueError as err:
        lg.log_error(err)
        raise UnknownSubprocessError(
            f'\n{result.stderr=}'
            f'\n{str(err)=}'
            f'\n{response=}'
        )
    if http_code != OK:
        lg.log_error(content)
        raise SubprocessError(http_code, content)
    return content


def fetch(env, subproc=True) -> DataSet:
    """
    Fetches the requested data. Returns content as a string.
    """
    content = None
    if subproc:
        content = subproc_fetch(env)
        print(f'{content=}')
    return DataSet.from_json(content)


def _run_subproc(env: dict) -> subprocess.CompletedProcess:
    source_dir = Path(PROC_REQ_DIR)
    return subprocess.run([PY_EXEC, source_dir / 'proc_req.py'],
                          stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE,
                          env=env,
                          text=True)


def _create_subproc_env(api_id=None,  # noqa CFQ002
                        api_ids=None,
                        spec_file_nm=None,
                        spec_str=None,
                        freq=None,
                        origin=None,
                        sort=None,
                        filter=None):
    """
    Returns dict with env for subprocess to run on.
    """
    env = os.environ.copy()
    if api_id is not None:
        env[API_ID] = str(api_id)
    if api_ids is not None:
        env[API_IDS] = str(api_ids)
    if spec_file_nm is not None:
        env['SPEC_FILE_NM'] = str(spec_file_nm)
    if spec_str is not None:
        env['SPEC_STR'] = spec_str
    if freq is not None:
        env[FREQ] = freq
    if origin is not None:
        env[ORIGIN] = origin
    if sort is not None:
        env[SORT] = sort
    if filter is not None:
        env[FILTER] = filter
    return env


def _fmt_ds_resp(ds: DataSet, fmt: str, page: bool, sort=True) -> Response:
    """
    Returns DataSet in Flask Response according to the prescribed format.
    """
    fmtd_ds = rpt.convert(dset=ds, fmt=fmt, sort=sort, page=page)
    resp = make_response(fmtd_ds)
    try:
        return RESP_META[fmt](resp, ds)
    except KeyError:
        raise ValueError(f"Unknown DataSet format: {fmt}")


def json_resp(resp, ds) -> Response:
    resp.mimetype = 'application/json'
    return resp


def csv_resp(resp, ds) -> Response:
    resp.mimetype = 'text/csv'
    resp.headers['Content-Disposition'] = \
        f'attachment; filename={ds.name}.csv'
    return resp


def html_resp(resp, ds) -> Response:
    resp.mimetype = 'text/html'
    return resp


RESP_META = {
    rpt.JSON: json_resp,
    rpt.CSV: csv_resp,
    rpt.HTML: html_resp,
    rpt.PTML: html_resp,
}
