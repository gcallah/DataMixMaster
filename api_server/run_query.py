# Copyright 2020 API MixMaster LLC. All rights reserved.
"""
This module alternatively uses a subprocess to fetch the
result of a query, or runs the query in the server process
itself.
"""

import os
import subprocess
from http.client import OK
from pathlib import Path

from flask import Response, make_response, Request

import common.log as lg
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
SORT = 'sort'
FILTER = 'filter'
NO_FILTER = 'no_filter'
STRIP_NAN = 'strip_nan'
ORIGIN = 'origin'
CLIENT_REQ = 'client_req'


def handle_fetch_req(request: Request, as_subprocess=True):
    """
    Handle requests to fetch data.
    """
    args = acmn.get_args(request)
    sort_order = args.get(SORT, ASC)
    if as_subprocess:
        env = _create_subproc_env(args)
        env[CLIENT_REQ] = 'True'
        dset = fetch(env, as_subprocess)
    else:
        dset = fetch(args, as_subprocess)
    # print(f'{dset=}')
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


def fetch(args, as_subprocess=True) -> DataSet:
    """
    Fetches the requested data. Returns content as a string.
    """
    content = None
    if as_subprocess:
        content = subproc_fetch(args)
    else:
        pass
    return DataSet.from_json(content)


def _run_subproc(env: dict) -> subprocess.CompletedProcess:
    source_dir = Path(PROC_REQ_DIR)
    return subprocess.run([PY_EXEC, source_dir / 'proc_req.py'],
                          stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE,
                          env=env,
                          text=True)


def _create_subproc_env(args):
    """
    Returns dict with env for subprocess to run on.
    """
    env = os.environ.copy()
    env.update(args)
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
        raise KeyError(f"Unknown DataSet format: {fmt}")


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
