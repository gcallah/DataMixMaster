"""
This is the test suite for html.py.
"""

from unittest import TestCase, skip
from common.html_out import par, tag_wrap, open_tag, th, TH
from common.html_out import close_tag, PAR, td, TD

HELLO = "Hello world!"
CLASS = "class"
TEST_TAG = "test"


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

    def test_open_tag(self):
        """
        Test generating an open tag.
        """
        ret = open_tag(TEST_TAG)
        self.assertEquals(ret, "<" + TEST_TAG + ">")

    def test_close_tag(self):
        """
        Test generating a close tag.
        """
        ret = close_tag(TEST_TAG)
        self.assertEquals(ret, "</" + TEST_TAG + ">")

    def test_tag_wrap(self):
        """
        Test general routine for wrapping text with tag.
        """
        ret = tag_wrap(TEST_TAG, HELLO)
        self.assertIn(HELLO, ret)
        self.assertIn(TEST_TAG, ret)

    def test_td(self):
        """
        Test outputting a table data element.
        """
        ret = td(HELLO)
        self.assertIn(HELLO, ret)
        self.assertIn(close_tag(TD), ret)

    def test_th(self):
        """
        Test outputting a table data element.
        """
        ret = th(HELLO)
        self.assertIn(HELLO, ret)
        self.assertIn(close_tag(TH), ret)

    def test_par(self):
        """
        Test outputting a HTML paragraph.
        """
        ret = par(HELLO)
        self.assertIn(HELLO, ret)
        self.assertIn(close_tag(PAR), ret)

    def test_par_w_attrs(self):
        attrs = {CLASS: "normal"}
        ret = par(HELLO, attrs=attrs)
        self.assertIn(CLASS, ret)

