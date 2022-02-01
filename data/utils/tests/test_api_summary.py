"""
Test module for api_summary.py.
"""
import pytest

import data.utils.api_summary as apisum

def test_main():
    assert(apisum.main() == 0)
