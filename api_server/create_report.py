"""
This should be split along ETL lines.
"""

import report.data_set as ds
import report.rpt as rpt

import api_server.run_aql_prog as rap


def create_report(dsrc_ids: list,
                  title: str,
                  missing_data: str,
                  data_fmt: str,
                  freq: str,
                  qry_str: dict):
    """
    Handle requests to fetch data.
    This should be arranged as an ETL process.
    """
    dset = fetch_data(dsrc_ids,
                      title,
                      missing_data,
                      freq,
                      qry_str)
    return format_data(dset, data_fmt)


def fetch_data(dsrc_ids,
               title: str,
               missing_data: str,
               freq: str,
               qry_str: dict):
    dset = rap.run_aql_prog(dsrc_ids,
                            title,
                            missing_data,
                            freq)
    # we should remove the name / title ambiguity
    dset.set_name(title)
    dset.set_qry_str(qry_str)  # record the query string for report
    dset.prep_for_delivery()
    return dset


def format_data(ds: ds.DataSet, data_fmt: str, sort=True):
    """
    """
    return rpt.convert(dset=ds, fmt=data_fmt, sort=sort)
