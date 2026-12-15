"""
This should be split along ETL lines.
"""
import api_data.api_query as aqry

import data.freq as frq

import datasource.sort_order as sord

import datasource.col as col
import datasource.missing_data as md

import report.data_set as ds
import report.rpt as rpt


def create_report(dsrc_ids: list,
                  title: str,
                  missing_data: str,  # probably should be obj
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


def _md_handler(missing_data: str):
    if not missing_data:
        missing_data = md.get_default()
    if not md.is_valid(missing_data):
        raise ValueError(f'Invalid missing data handling: {missing_data}')
    return missing_data


def _frq_handler(freq: str):
    if not freq:
        freq = frq.get_default()
    if not frq.is_valid(freq):
        raise ValueError(f'Invalid frequency: {freq}')
    return freq


def fetch_data(dsrc_ids,
               title: str,
               missing_data: str,
               freq: str,
               qry_str: dict) -> ds.DataSet:
    missing_data = _md_handler(missing_data)
    freq = _frq_handler(freq)
    dset = build_data_set(dsrc_ids, title, missing_data, freq)
    # we should remove the name / title ambiguity
    dset.set_name(title)
    dset.set_qry_str(qry_str)  # record the query string for report
    dset.prep_for_delivery()
    return dset


"""
Building the joined DataSet. This replaced the AQL parse tree that
/Reports/create used to build and run.
"""
FIRST_ORIGIN = 'start_day'  # resampling origin for the first data set
DEF_COL_TYPE = col.FLOAT64


def fetch_dset(api_id: str) -> ds.DataSet:
    """
    Fetch one data source's data and make a DataSet of it.
    """
    try:
        dsrc = aqry.fetch_obj_by_key(api_id)
        if not dsrc:
            raise ValueError(f'No API found with {api_id=}.')
        api_data = aqry.get_data_source_data(api_id)
        if not api_data:
            raise ValueError(f'No data found for {api_id=}.')
        return ds.dset_from_raw_data(api_id, api_data, datasource=dsrc)
    except Exception as e:
        raise ValueError(f'A data source {api_id} you included is '
                         f'unavailable: {e}') from e


def _one_col(dset: ds.DataSet, col_nm) -> ds.DataSet:
    one_col = ds.new_ds(dset)
    one_col.select_col(col_nm)
    return one_col


def _type_col(dset: ds.DataSet, col_nm) -> ds.DataSet:
    """
    Cast a column to float, unless that leaves it all nulls.
    """
    orig = _one_col(dset, col_nm)
    typed = ds.new_ds(orig)
    typed.retype_col(DEF_COL_TYPE)
    return orig if typed.is_col_all_null(0) else typed


def to_freq(dset: ds.DataSet, freq: str, origin: str) -> ds.DataSet:
    """
    Type each column, then convert each to `freq`.
    Each column is converted on its own because the conversion
    method depends on the column's domain.
    """
    dset = ds.join_data_sets([_type_col(dset, col_nm)
                              for col_nm in dset.get_col_names()])
    cols = []
    for col_nm in dset.get_col_names():
        col = _one_col(dset, col_nm)
        col.adj_freq(freq, origin=origin)
        cols.append(col)
    return ds.join_data_sets(cols)


def build_data_set(dsrc_ids: list,
                   title: str,
                   missing_data: str,
                   freq: str) -> ds.DataSet:
    """
    Fetch each data source, convert it to `freq`, join them,
    then title, fill and sort the result.
    Later data sets are resampled from the first one's last date,
    so that their periods line up with it.
    """
    dsets = []
    for api_id in dsrc_ids:
        origin = dsets[0].get_last_date() if dsets else FIRST_ORIGIN
        dsets.append(to_freq(fetch_dset(api_id), freq, origin))
    dset = ds.join_data_sets(dsets)
    if title:
        dset.set_name(title)
    dset.fill_missing_data(method=missing_data)
    dset.sort(sord.ASC)
    return dset


def format_data(ds: ds.DataSet, data_fmt: str, sort=True):
    return rpt.convert(dset=ds, fmt=data_fmt, sort=sort)
