
"""
Tests for our missing data handlers module.
"""
import datasource.missing_data as md

PREV_VAL = 1
NEXT_VAL = 2
AVG = (PREV_VAL + NEXT_VAL) / 2


def test_get_missing_data_map():
    assert isinstance(md.get_missing_data_map(), dict)


"""
Most of these tests probably aren't needed as we'll have pandas do this work.
"""


def test_is_valid_md_handling():
    assert md.is_valid_md_handling(md.REMOVE)


def test_is_not_valid_md_handling():
    assert not md.is_valid_md_handling('Nonsense MD handler')


def test_remove_handler():
    assert md.remove(PREV_VAL, NEXT_VAL) is None


def test_use_zero_handler():
    assert md.use_zero(PREV_VAL, NEXT_VAL) == 0


def test_use_prev_handler():
    assert md.use_prev(PREV_VAL, NEXT_VAL) == PREV_VAL


def test_use_next_handler():
    assert md.use_next(PREV_VAL, NEXT_VAL) == NEXT_VAL


def test_use_interpolate_handler():
    assert md.interpolate(PREV_VAL, NEXT_VAL) == AVG


def test_use_interpolate_handler_no_prev():
    assert md.interpolate(None, NEXT_VAL) == NEXT_VAL


def test_use_interpolate_handler_no_next():
    assert md.interpolate(PREV_VAL, None) == PREV_VAL


def test_all_handlers():
    """
    This just tests that all of the handlers are callable:
        if we screw up and fail to provide a handler for some handler code,
        this will blow up.
    """
    for handler in md.get_missing_data_map():
        md.calc_missing_val(handler, PREV_VAL, NEXT_VAL)
