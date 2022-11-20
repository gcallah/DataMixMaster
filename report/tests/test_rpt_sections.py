from copy import deepcopy

import pytest

import report.rpt_sections as rsects

SAMPLE_SECT = {rsects.NAME: rsects.GRAPH, rsects.TEXT: 'Yo graph!',
               rsects.ENABLED: True}
SAMPLE_SECTS = [SAMPLE_SECT]


@pytest.fixture(scope='function')
def sample_sects():
    return deepcopy(SAMPLE_SECTS)


@pytest.fixture(scope='function')
def rpt_sections():
    return rsects.RptSections(deepcopy(SAMPLE_SECTS))


def test_rpt_sections_init(sample_sects):
    assert isinstance(rsects.RptSections(sample_sects), rsects.RptSections)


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


def test_rpt_sections_init_bad_enabled(sample_sects):
    sample_sects[0][rsects.ENABLED] = 17
    with pytest.raises(TypeError):
        rsects.RptSections(sample_sects)


def test_get_sections(rpt_sections):
    ret = rpt_sections.get_sections()
    assert isinstance(ret, list)
    assert len(ret) > 0
