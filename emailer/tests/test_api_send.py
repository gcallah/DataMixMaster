"""
Test module for api_send.py
"""

import emailer.api_send as asend

TEST_TO = 'gcallah@mac.com'
TEST_SUBJ = 'Test Email'
TEST_CONTENT = 'Some nonsense!'


def test_send_mail():
    ret = asend.send_mail(TEST_TO, TEST_SUBJ, TEST_CONTENT,
                          from_email=asend.DEF_SENDER)
    assert ret is not None
