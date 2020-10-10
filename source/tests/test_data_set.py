"""
This file contains the tests for the DataSet class.
"""

from unittest import TestCase
from unittest.mock import Mock

from source.data_set import DataSet, NAME


class TestDataSet(TestCase):

    def setUp(self):
        self.api = dict()
        self.resp = Mock()
        self.resp.json = lambda: dict()

    def tearDown(self):
        self.api = None
        self.resp = None

    def test_to_json(self):
        """
        Testing whether to_json() really creates a dictionary.
        """
        ds = DataSet(name="hello world", descr="I'm here for my test.")
        self.assertTrue(type(ds.to_json()) is dict)

    def test_repr(self):
        """
        Make sure `__repr__()` returns a dictionary with NAME as a key.
        """
        ds = DataSet(name="hello world", descr="I'm here for my test.")
        self.assertIn(NAME, repr(ds))

    def test_len_no_data(self):
        """
        Testing whether dataset's len method return number of rows
        """
        ds = DataSet(name="hello world", descr="I'm here for my test.")
        self.assertEqual(len(ds), 0)
