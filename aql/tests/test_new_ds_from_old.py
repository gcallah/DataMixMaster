import aql.new_ds_from_old as newds
import report.data_set as ds

NEW_COL_NM = "q"


def test_is_valid_filter():
    assert newds.is_valid_filter(newds.FILTER_NAN)


def test_is_not_valid_filter():
    assert not newds.is_valid_filter('Not a valid filter.')


def test_new_ds():
    """
    Test copying a dataset makes a true duplicate.
    """
    new_dset = newds._new_ds(ds.TEST_DS1)
    assert new_dset == ds.TEST_DS1


def test_select_rows():
    """
    Test whether are select rows func returns a subset of the original.
    """
    new_dset = newds.select_rows(ds.TEST_DS1, f"{ds.TEST_COL_NM} < 2")
    assert len(new_dset) <= len(ds.TEST_DS1)
    newer_dset = newds.select_rows(ds.TEST_DS1, f"{ds.TEST_COL_NM} > 2")
    assert len(newer_dset) == 0


def test_rename_col():
    """
    Test renaming a column.
    """
    new_dset = newds.rename_col(ds.TEST_DS1, ds.TEST_COL_NM, NEW_COL_NM)
    assert NEW_COL_NM in new_dset
