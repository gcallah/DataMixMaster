"""
Tests for build_data_set(), which makes the joined DataSet for a report.
The data source calls are patched so no database or network is needed.

data/build_data_set_expected.json holds what the old AQL engine produced
for each of CASES. build_data_set() replaced it and must give the same
results.
"""
import json
import os
from unittest.mock import patch

import numpy as np
import pytest

import data.domain as dom
import data.freq as frq

import datasource.col as col
import datasource.data_frame as dfr
import datasource.date_index as di
import datasource.missing_data as md

import report.create_report as crpt
import report.data_set as ds

MONTHLY_TOTALS = 'monthly_totals'
MONTHLY_RATE = 'monthly_rate'
QTRLY_RATE = 'qtrly_rate'
WITH_GAP = 'with_gap'
TEXT_COL = 'text_col'


def _dset(name, cols, rows, start, freq, domain=dom.DEFAULT):
    """
    A DataSet with every column in `domain`, dated at the start of each
    period, as FRED and the other sources date them.
    """
    index = di.DateIndex(start=start, periods=len(rows), freq=str(freq))
    index.index = di.floor(index.index, frq.Freq(str(freq)))
    return ds.DataSet(
        name,
        dfr.DataFrame(data=rows, cols=cols, index=index),
        freq,
        descr=name,
        cols=[col.Col(name=nm, domain=domain) for nm in cols],
    )


def make_dset(api_id):
    """
    Called fresh for every fetch, so one run can't alter another's input.
    """
    makers = {
        MONTHLY_TOTALS: lambda: _dset(
            'Monthly totals', ['sales', 'units'],
            [[1, 10], [2, 20], [4, 40], [8, 80], [16, 160], [32, 320]],
            '2020-01-01', frq.MONTHLY, dom.TOTAL),
        MONTHLY_RATE: lambda: _dset(
            'Monthly rate', ['rate'],
            [[1.0], [2.0], [4.0], [3.0], [5.0], [7.0]],
            '2020-01-01', frq.MONTHLY, dom.RATE),
        QTRLY_RATE: lambda: _dset(
            'Quarterly rate', ['qrate'],
            [[2.5], [3.5]],
            '2020-01-01', frq.QUARTERLY, dom.RATE),
        WITH_GAP: lambda: _dset(
            'With a gap', ['gappy'],
            [[1.0], [np.nan], [3.0], [4.0], [np.nan], [6.0]],
            '2020-01-01', frq.MONTHLY, dom.AVERAGE),
        TEXT_COL: lambda: _dset(
            'Strings', ['label', 'num'],
            [['a', '1'], ['b', '2'], ['c', '3']],
            '2020-01-01', frq.MONTHLY),
    }
    return makers[api_id]()


def _patched(func, *args):
    with patch('api_data.api_query.fetch_obj_by_key',
               return_value=object()), \
         patch('api_data.api_query.get_data_source_data',
               return_value={'some': 'data'}), \
         patch('report.data_set.dset_from_raw_data',
               side_effect=lambda api_id, data, datasource:
               make_dset(api_id)):
        return func(*args)


EXPECTED_FILE = os.path.join(os.path.dirname(__file__), 'data',
                             'build_data_set_expected.json')

CASES = [
    ([MONTHLY_TOTALS], frq.MONTHLY, md.REMOVE),
    ([MONTHLY_TOTALS], frq.QUARTERLY, md.REMOVE),
    ([MONTHLY_TOTALS, MONTHLY_RATE], frq.QUARTERLY, md.REMOVE),
    ([MONTHLY_RATE, QTRLY_RATE], frq.MONTHLY, md.LEAVE),
    ([QTRLY_RATE, MONTHLY_TOTALS], frq.MONTHLY, md.PREV),
    ([MONTHLY_TOTALS, QTRLY_RATE], frq.QUARTERLY, md.NEXT),
    ([WITH_GAP], frq.MONTHLY, md.ZERO),
    ([WITH_GAP, MONTHLY_RATE], frq.MONTHLY, md.PREV),
    ([TEXT_COL], frq.MONTHLY, md.LEAVE),
]


def _expected(ids, freq, mdata):
    with open(EXPECTED_FILE) as f:
        for case in json.load(f):
            if (case['ids'], case['freq'], case['mdata']) == \
                    (ids, freq, mdata):
                return case
    raise KeyError(f'No expected result for {ids=} {freq=} {mdata=}')


@pytest.mark.parametrize('ids, freq, mdata', CASES)
def test_matches_old_results(ids, freq, mdata):
    dset = _patched(crpt.build_data_set, ids, 'A title', mdata, freq)
    expected = _expected(ids, freq, mdata)
    assert dset.get_col_names() == expected['cols']
    assert dset.to_csv() == expected['csv']


def test_totals_summed_rates_averaged():
    """
    A spot check that reads without the JSON file.
    """
    dset = _patched(crpt.build_data_set, [MONTHLY_TOTALS, MONTHLY_RATE],
                    'T', md.REMOVE, frq.QUARTERLY)
    lines = dset.to_csv().splitlines()
    assert lines[0] == 'date,sales,units,rate'
    assert lines[1].startswith('2020-01,7.0,70.0,2.333')


def test_title_set():
    dset = _patched(crpt.build_data_set, [MONTHLY_RATE], 'My report',
                    md.REMOVE, frq.MONTHLY)
    assert dset.get_name() == 'My report'


def test_fetch_failure_names_source():
    with patch('api_data.api_query.fetch_obj_by_key', return_value=None):
        with pytest.raises(ValueError, match='nonesuch'):
            crpt.build_data_set(['nonesuch'], 'T', md.REMOVE, frq.MONTHLY)
