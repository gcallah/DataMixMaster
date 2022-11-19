from copy import deepcopy

import pytest

import report.rpt_sections as rsects

SAMPLE_SECT = {rsects.NAME: rsects.GRAPH, rsects.TEXT: 'Yo graph!',
               rsects.ENABLED: True}
SAMPLE_SECTS = [SAMPLE_SECT]


@pytest.fixture(scope='function')
def sample_sects():
    return deepcopy(SAMPLE_SECTS)


def test_rpt_sections_init_no_sections():
    """
    Can't pass an empty list of sections.
    """
    with pytest.raises(ValueError):
        rsects.RptSections([])


def test_rpt_sections_init_missing_name(sample_sects):
    del sample_sects[0][rsects.NAME]
    with pytest.raises(ValueError):
        rsects.RptSections(sample_sects)


def test_rpt_sections_init_missing_text(sample_sects):
    del sample_sects[0][rsects.TEXT]
    with pytest.raises(ValueError):
        rsects.RptSections(sample_sects)


def test_rpt_sections_init_missing_enabled(sample_sects):
    del sample_sects[0][rsects.ENABLED]
    with pytest.raises(ValueError):
        rsects.RptSections(sample_sects)


def test_rpt_sections_init(sample_sects):
    assert isinstance(rsects.RptSections(sample_sects), rsects.RptSections)
