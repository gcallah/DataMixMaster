
"""
Test module for report.py.
"""
import pytest

import report.rpt as rpt

TEST_SRC_IDS = ['asc', 'dfg']
TEST_BAD_SRC_IDS = [46.8, 'dfg']
TEST_NM = 'Test name'


def test_init():
    report = rpt.Report(TEST_NM, src_ids=TEST_SRC_IDS)
    assert isinstance(report, rpt.Report)
    assert report.get_name() == TEST_NM
    assert len(report) == len(TEST_SRC_IDS)

def test_bad_init():
    with pytest.raises(ValueError):
        report = rpt.Report(TEST_NM, src_ids=TEST_BAD_SRC_IDS)

def test_add_src_id():
    report = rpt.Report(TEST_NM, src_ids=TEST_SRC_IDS)
    prev = len(report)
    report.add_src_id('new_id')
    assert len(report) == prev + 1
