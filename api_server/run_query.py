# Copyright 2020 API MixMaster LLC. All rights reserved.
"""
This module alternatively uses a subprocess to fetch the
result of a query, or runs the query in the server process
itself.
"""

import os
from pathlib import Path

from flask import Response, make_response, Request

from common.str_utils import is_true
import datasource.sort_order as sord
import report.data_set as ds
import report.rpt_params as rparam
import report.rpt as rpt
import api_server.api_common as acmn

import api_server.proc_req as pr

PROC_REQ_DIR = os.getenv('PROC_REQ_DIR',
                         default=Path(__file__).parent.absolute())

# python executable
PY_EXEC = os.getenv('PY_EXEC', default='python')

# where will subprocess response be in the output?
RESP_FLD = 1

FMT = rparam.FMT
FREQ = rparam.FREQ
PAGE = rparam.PAGE
SORT = rparam.SORT
ORIGIN = rparam.ORIGIN
TITLE = rparam.TITLE
SPEC_FILE_NM = rparam.SPEC_FILE_NM
MISSING_DATA = rparam.MISSING_DATA
START_DATE = rparam.START_DATE
END_DATE = rparam.END_DATE


def handle_fetch_req(request: Request, as_subprocess=False):
    """
    Handle requests to fetch data.
    We used to run this as a subprocess... no more! The flag
    can be removed whenever...
    """
    args = acmn.get_args(request)
    sort_order = args.get(SORT, sord.get_def_order())
    dset = fetch(args, as_subprocess)
    title = args.get(TITLE)
    # Why is this done here?
    if title is not None:
        dset.set_title(args.get(TITLE))
    start_date = args.get(START_DATE, None)
    end_date = args.get(END_DATE, None)
    if start_date or end_date:
        dset.set_date_range(start_date, end_date)
    dset.prep_for_delivery(order=sort_order)
    return _fmt_ds_resp(dset,
                        fmt=_get_resp_format(args),
                        page=is_true(args.get(PAGE, 'true')))


def _get_resp_format(args):
    fmt = args.get(FMT, rpt.JSON)
    return fmt


def fetch(args, as_subprocess=True) -> ds.DataSet:
    """
    Fetches the requested data. Returns content as a string.
    """
    return pr.fetch_ds(args)


def _fmt_ds_resp(ds: ds.DataSet, fmt: str, page: bool, sort=True) -> Response:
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
