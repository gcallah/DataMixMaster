
"""
Tests for the FRED bulk loader.
"""
import datasource.bulk_adders.fred_adder as fadd


def test_main():
    """
    Should fail of no load region is set.
    """
    fadd.LOAD_REGION=''
    assert fadd.main() != 0
