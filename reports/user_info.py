"""
Report on signed-up users.

*** UNDER DEVELOPMENT -- NOT READY FOR PRODUCTION USE ***
"""
import smtplib
import ssl
import os
import sys
import email
from contextlib import contextmanager

import common.log as lg
import user_auth as ua


SMTP_SERV_HOST = os.getenv('SMTP_SERV_HOST')
SMTP_SERV_PORT = 587

SENDER = os.getenv('SENDER')
RECEIVER = os.getenv('RECEIVER')
SENDER_PW = os.getenv('SENDER_PW')

FAILED_EXT_STATUS = 1


def run():
    send_report(report=get_report())


def get_report():
    lg.log_info("Assembling user info report ...")
    user_json = ua.get_all_users_json()
    if len(user_json) == 0:
        lg.log_error("No users found.")
        sys.exit(FAILED_EXT_STATUS)
    return _col_headers(user_json) + _body(user_json)


def _col_headers(user_json) -> str:
    return ",".join([col for col in user_json[0].keys()]) + "\n"


def _body(user_json) -> str:
    ret = ""
    for row in user_json:
        ret += ",".join([str(val) for val in row.values()]) + "\n"
    return ret


def send_report(report):
    with _stmp_conn() as smtp:
        _send_mail(smtp, report)


def _login(smtp):
    smtp.login(SENDER, SENDER_PW)


def _send_mail(smtp, report):
    lg.log_info(f'Sending user info report to {RECEIVER} ...')
    msg = email.message.EmailMessage()
    msg['Subject'] = "User Report"
    msg['From'] = SENDER
    msg['To'] = RECEIVER
    msg.add_attachment(report)
    smtp.sendmail(SENDER, RECEIVER, msg.as_string())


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
    lg.log_info('Opening SMTP connection ...')
    smtp = smtplib.SMTP(
        SMTP_SERV_HOST,
        SMTP_SERV_PORT,
    )
    smtp.starttls(
        context=ssl.create_default_context()
    )
    return smtp


def _close_connection(smtp):
    lg.log_info('Closing SMTP connection ...')
    smtp.quit()


if __name__ == '__main__':
    run()
