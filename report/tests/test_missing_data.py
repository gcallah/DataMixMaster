
"""
Tests for our missing data handlers module.
"""
import report.missing_data as md


def test_get_missing_data_map():
    md_map = md.get_missing_data_map()
    assert isinstance(md_map, dict)


def test_is_valid_md_handling():
    assert md.is_valid_md_handling(md.NAN)


def test_is_not_valid_md_handling():
    assert not md.is_valid_md_handling('Nonsense MD handler')
