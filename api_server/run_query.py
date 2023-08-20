"""
This should be named extract I think.
"""

from common.constants import (
    END_DATE,
    SORT,
    START_DATE,
)

import datasource.sort_order as sord

import report.data_set as ds
import report.rpt as rpt
from report.rpt_form import (
    TITLE,
)

import api_server.proc_req as pr
from api_server.proc_req import (
    FMT,
)


def handle_fetch_req(args: dict):
    """
    Handle requests to fetch data.
    """
    dset = get_ret_data(args)
    ret = _fmt_ds_resp(dset,
                       fmt=args.get(FMT, rpt.JSON))
    return ret


def _set_date_range(dset, start_date, end_date):
    if start_date or end_date:
        dset.set_date_range(start_date, end_date)


def _set_sort_order(dset, sort_order):
    dset.set_sort_order(sort_order)


def get_ret_data(args: dict):
    print(f'In get_ret_data: {args=}')
    dset = pr.fetch_ds(args)
    # we should remove the name / title ambiguity
    dset.set_name(args.get(TITLE, dset.get_name()))
    dset.set_params(args)
    _set_date_range(dset, args.get(START_DATE), args.get(END_DATE))
    _set_sort_order(dset, args.get(SORT, sord.get_default()))
    dset.prep_for_delivery()
    return dset


def _fmt_ds_resp(ds: ds.DataSet, fmt: str, sort=True):
    """
    """
    return rpt.convert(dset=ds, fmt=fmt, sort=sort)
