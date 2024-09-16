import data.freq as frq

import datasource.sources.test_source as ts


def test_get_data_default():
    assert isinstance(ts.get_data(), list)


def test_get_data_monthly():
    ret = ts.get_data(frq.ALT_MONTHLY)
    assert len(ret) == 24
    assert isinstance(ret, list)
    assert isinstance(ret[0], dict)


def test_get_data_quarterly():
    ret = ts.get_data(frq.QUARTERLY)
    print(ret)
    assert len(ret) == 8
    assert isinstance(ret, list)
    assert isinstance(ret[0], dict)


def test_get_data_annually():
    ret = ts.get_data(frq.ALT_ANNUALLY)
    assert len(ret) == 2
    assert isinstance(ret, list)
    assert isinstance(ret[0], dict)
