"""
Report on signed-up users.

*** UNDER DEVELOPMENT -- NOT READY FOR PRODUCTION USE ***
"""
import smtplib
import ssl
import os
from contextlib import contextmanager

import common.log as lg


SMTP_SERV_HOST = os.getenv('SMTP_SERV_HOST')
SMTP_SERV_PORT = 587

SENDER = os.getenv('SENDER')
RECEIVER = os.getenv('RECEIVER')
SENDER_PW = os.getenv('SENDER_PW')

TEST_MESSAGE = """Subject: SMTP e-mail test

This is a test e-mail message.
"""


def run():
    send_report(msg=get_report())


def get_report():
    return TEST_MESSAGE


def send_report(msg=None):
    with _stmp_conn() as smtp:
        _send_mail(smtp, msg)


def _login(smtp):
    smtp.login(SENDER, SENDER_PW)


def _send_mail(smtp, msg):
    lg.log_info(f'Sending user info report to {RECEIVER}')
    smtp.sendmail(SENDER, RECEIVER, msg)


@contextmanager
def _stmp_conn():
    # TODO: turn into a context
    smtp = _open_connection()
    _login(smtp)
    try:
        yield smtp
    finally:
        _close_connection(smtp)


def _open_connection():
    lg.log_info('Opening SMTP connection')
    smtp = smtplib.SMTP(
        SMTP_SERV_HOST,
        SMTP_SERV_PORT,
    )
    smtp.starttls(
        context=ssl.create_default_context()
    )
    return smtp


def _close_connection(smtp):
    lg.log_info('Closing SMTP connection.')
    smtp.quit()


if __name__ == '__main__':
    run()
