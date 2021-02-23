# Copyright © 2020 API MixMaster LLC. All rights reserved.
"""
This is the test suite for html.py.
"""

from unittest import TestCase
from common.html_out import (
    par, tag_wrap, open_tag, th, TH, TABLE, table,
    THEAD, thead, TBODY, BODY, body, tbody, HTML_TAG, html_doc, metadata, HEAD,
    STYLE, style, download, A, div, DIV
)
from common.html_out import close_tag, PAR, td, TD, dropdown_div
from common.html_out import DROPDOWN_CLS, HREF, link, _add_attr, CLASS
from common.html_out import drop_button, BUTTON, DROPDOWN_BTN_CLS
from common.html_out import drop_items, page_head
from scripts.state_common import DOWNLOAD

HELLO = "Hello world!"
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

    def test_page_head(self):
        self.assertIn(HELLO, page_head(HELLO))

    def test_drop_items(self):
        """
        Test our dropdown items func.
        """
        items = drop_items(HELLO)
        # a print so we can eyeball the tag!
        print(items)
        self.assertIn(HELLO, items)

    def test_drop_button(self):
        """
        Test our dropdown button func.
        """
        btn = drop_button(HELLO)
        # a print so we can eyeball the tag!
        print(btn)
        self.assertIn(CLASS, btn)
        self.assertIn(BUTTON, btn)
        self.assertIn(DROPDOWN_BTN_CLS, btn)

    def test_add_attr(self):
        """
        Test adding an attr to set of attrs.
        """
        attrs = _add_attr(CLASS, HELLO, None)
        self.assertIn(CLASS, attrs)
        attrs = _add_attr(HREF, HELLO, attrs)
        # Make sure we didn't wipe out previous attrs!
        self.assertIn(CLASS, attrs)
        self.assertIn(HREF, attrs)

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

    def test_metadata(self):
        """
        Test outputting text wrapped in HEAD tags.
        """
        ret = metadata(HELLO)
        # a print so we can eyeball the tag!
        self.assertIn(HELLO, ret)
        self.assertIn(close_tag(HEAD), ret)

    def test_style(self):
        """
        Test outputting text wrapped in STYLE tags.
        """
        ret = style(HELLO)
        # a print so we can eyeball the tag!
        self.assertIn(open_tag(STYLE), ret)
        self.assertIn(HELLO, ret)
        self.assertIn(close_tag(STYLE), ret)

    def test_html_doc(self):
        """
        Test outputting a HTML page.
        """
        ret = html_doc(HELLO)
        # a print so we can eyeball the tag!
        self.assertIn(HELLO, ret)
        self.assertIn(close_tag(HTML_TAG), ret)

    def test_body(self):
        """
        Test outputting a HTML body.
        """
        ret = body(HELLO)
        # a print so we can eyeball the tag!
        self.assertIn(HELLO, ret)
        self.assertIn(close_tag(BODY), ret)

    def test_link(self):
        self.assertIn(HREF, link(HELLO, "hello.html"))

    def test_dropdown_div(self):
        """
        Test surrounding text in a dropdown div.
        """
        ret = dropdown_div(HELLO)
        self.assertIn(DROPDOWN_CLS, ret)

    def test_table(self):
        """
        Test outputting a table data element.
        """
        ret = table(HELLO)
        self.assertIn(TABLE, ret)
        self.assertIn(close_tag(TABLE), ret)

    def test_thead(self):
        """
        Test outputting a table data element.
        """
        ret = thead(HELLO)
        self.assertIn(THEAD, ret)
        self.assertIn(close_tag(THEAD), ret)

    def test_tbody(self):
        """
        Test outputting a table data element.
        """
        ret = tbody(HELLO)
        self.assertIn(TBODY, ret)
        self.assertIn(close_tag(TBODY), ret)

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
        # a print so we can eyeball the tag!
        print(ret)
        self.assertIn(HELLO, ret)
        self.assertIn(close_tag(TH), ret)

    def test_par_w_attrs(self):
        attrs = {CLASS: "normal",
                 DOWNLOAD: None}

        ret = par(HELLO, attrs=attrs)

        # a print so we can eyeball the tag!
        print(ret)
        self.assertIn(CLASS, ret)
        self.assertIn(CLASS, ret)
        self.assertNotIn("None", ret)
        self.assertIn(close_tag(PAR), ret)

    def test_download(self):
        ret = download(HELLO, HELLO)
        print(ret)
        self.assertIn(A, ret)
        self.assertIn(HREF, ret)
        self.assertIn(BUTTON, ret)
        self.assertIn(DOWNLOAD, ret)

    def test_div(self):
        ret = div(HELLO, class_="test")
        self.assertIn(DIV, ret)
        self.assertIn(HELLO, ret)
        self.assertIn("test", ret)
