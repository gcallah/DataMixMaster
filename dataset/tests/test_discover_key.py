import dataset.discover_key as dkey


def test_parse_period_code():
    assert dkey.parse_period_code("7D") == (7, "D")
    # 'm' should be converted to upper
    assert dkey.parse_period_code("3m") == (3, "M")
