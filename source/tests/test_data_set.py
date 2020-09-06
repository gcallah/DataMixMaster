from unittest import TestCase
from unittest.mock import Mock

from source.data_set import DataSet


class TestDataSet(TestCase):

    def test_to_json(self):
        api = dict()
        resp = Mock()
        resp.json = lambda: dict()

        ds = DataSet(api=api, resp=resp)

        self.assertTrue(type(ds.to_json()) is dict)
