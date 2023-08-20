"""
This should be split along ETL lines.
"""

import report.data_set as ds
import report.rpt as rpt
from report.rpt_form import (
    TITLE,
)

import api_server.proc_req as pr
from api_server.proc_req import (
    FMT,
)


def get_report_data(dsrc_ids: list, args: dict):
    """
    Handle requests to fetch data.
    """
    dset = fetch_data(dsrc_ids, args)
    return format_data(dset, fmt=args.get(FMT, rpt.JSON))


def fetch_data(dsrc_ids, args: dict):
    dset = pr.fetch_ds(dsrc_ids, args)
    # we should remove the name / title ambiguity
    dset.set_name(args.get(TITLE, dset.get_name()))
    dset.set_params(args)
    dset.prep_for_delivery()
    return dset


def format_data(ds: ds.DataSet, fmt: str, sort=True):
    """
    """
    return rpt.convert(dset=ds, fmt=fmt, sort=sort)
