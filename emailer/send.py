import smtplib
import ssl
import email
import os
import typing
import sys

from contextlib import contextmanager

import common.log as lg


SENDER = os.getenv('SENDER')
SENDER_PW = os.getenv('SENDER_PW')
SMTP_SERV_HOST = os.getenv('SMTP_SERV_HOST')
CSV_EXT = '.csv'
SMTP_SERV_PORT = 587


def send_mail(
        subject: str,
        recipients: typing.List[str],
        html_body: str = None,
        attachment: str = None
):
    with _stmp_conn() as smtp:
        _send_mail(smtp, html_body, attachment, subject, recipients)


def _login(smtp):
    smtp.login(SENDER, SENDER_PW)


def _send_mail(smtp, html_body, attachment, subject, recipients):
    lg.log_info(f'Sending {subject} to {recipients} ...')
    smtp.sendmail(SENDER, recipients, _build_message(attachment,
                                                     html_body,
                                                     subject,
                                                     recipients))


def _build_message(attachment, html_body, subject, recipients):
    msg = email.message.EmailMessage()
    msg['Subject'] = subject
    msg['From'] = SENDER
    msg['To'] = ",".join(recipients)
    if html_body:
        msg.set_content(html_body, subtype='html')
    if attachment:
        msg.add_attachment(attachment, filename=_slugify(subject) + CSV_EXT)
    return msg.as_string()


def _slugify(s: str):
    """
    Lower-cases string and converts spaces and dashes to underscores.
    """
    s = s.lower()
    s = s.replace(" ", "_")
    s = s.replace("-", "_")
    return s


@contextmanager
def _stmp_conn():
    smtp = _open_connection()
    _login(smtp)
    try:
        yield smtp
    finally:
        _close_connection(smtp)


def _open_connection():
    lg.log_info('Opening SMTP connection ...')
    lg.log_info(f'{SMTP_SERV_HOST=}')
    lg.log_info(f'{SMTP_SERV_PORT=}')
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
    if len(sys.argv) < 4:
        lg.log_info(f"Not enough parameters. Must supply - in this order - "
                    f"subject, (comma-separated) list of recipients, and html "
                    f"body.")
        sys.exit(1)
    send_mail(
        subject=sys.argv[1],
        recipients=sys.argv[2].split(','),
        html_body=sys.argv[3]
    )
