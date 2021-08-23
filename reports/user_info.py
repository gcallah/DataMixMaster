"""
Report on signed-up users.

*** UNDER DEVELOPMENT -- NOT READY FOR PRODUCTION USE ***
"""
import smtplib
import ssl
import os

SMTP_SERV_HOST = os.getenv('SMTP_SERV_HOST')
SMTP_SERV_PORT = 587

SENDER = os.getenv('SENDER')
RECEIVER = os.getenv('RECEIVER')
SENDER_PW = os.getenv('SENDER_PW')

TEST_MESSAGE = f"""Subject: SMTP e-mail test

This is a test e-mail message.
"""


def run():
    send_report(msg=TEST_MESSAGE)


def send_report(msg=None):
    smtp = _establish_connection()
    _send_mail(smtp, msg)
    _close_connection(smtp)
    print("Done!")


def _login(smtp):
    smtp.login(SENDER, SENDER_PW)


def _send_mail(smtp, msg):
    smtp.sendmail(SENDER, RECEIVER, msg)


def _establish_connection():
    # TODO: turn into a context
    smtp = smtplib.SMTP(
        SMTP_SERV_HOST,
        SMTP_SERV_PORT,
    )
    smtp.starttls(
        context=ssl.create_default_context()
    )
    _login(smtp)
    return smtp


def _close_connection(smtp):
    smtp.quit()


if __name__ == '__main__':
    run()
