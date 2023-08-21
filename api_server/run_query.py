"""
This should be split along ETL lines.
"""

import report.data_set as ds
import report.rpt as rpt

import api_server.proc_req as pr
from api_server.proc_req import (
    FMT,
)


def create_report(dsrc_ids: list,
                  title: str,
                  missing_data: str,
                  args: dict):
    """
    Handle requests to fetch data.
    This should be arranged as an ETL process.
    """
    dset = fetch_data(dsrc_ids,
                      title,
                      missing_data,
                      args)
    return format_data(dset, fmt=args.get(FMT, rpt.JSON))


def fetch_data(dsrc_ids,
               title: str,
               missing_data: str,
               args: dict):
    dset = pr.fetch_ds(dsrc_ids,
                       title,
                       missing_data,
                       args)
    # we should remove the name / title ambiguity
    dset.set_name(title)
    dset.set_params(args)
    dset.prep_for_delivery()
    return dset


def format_data(ds: ds.DataSet, fmt: str, sort=True):
    """
    """
    return rpt.convert(dset=ds, fmt=fmt, sort=sort)
