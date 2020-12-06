"""
This is the test suite for html.py.
"""

from unittest import TestCase, skip
from common.html_out import par

HELLO = "Hello world!"


class HTMLTestCase(TestCase):
    def setUp(self):
        """
        Maybe nothing to do here... ever? But just keep it in for when we
        might need it.
        """
        pass

    def tearDown(self):
        """
        Maybe nothing to do here... ever? But just keep it in for when we
        might need it.
        """
        pass

    def test_par(self):
        """
        Test outputting a HTML paragraph.
        """
        ret = par(HELLO)
        self.assertIn(HELLO, ret)

