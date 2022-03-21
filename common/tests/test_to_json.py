
"""
Tests our convert to JSON package.
"""

import json

import common.to_json as tjs


def test_to_json():
    """
    This will blow up if not valid JSON.
    """
    jret = json.dumps(tjs.to_json(tjs.TestObj()), indent=4)
    assert isinstance(jret, str)
