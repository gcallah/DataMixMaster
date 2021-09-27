import smtplib
import ssl
import email
import os
import typing
import sys

from contextlib import contextmanager

import common.log as lg


SMTP_SERV_HOST = os.getenv('SMTP_SERV_HOST')
CSV_EXT = '.csv'
SMTP_SERV_PORT = 587


def send_mail(
        sender: str,
        sender_pw: str,
        subject: str,
        recipients: typing.List[str],
        html_body: str = None,
        attachment: str = None
):
    with _stmp_conn(sender, sender_pw) as smtp:
        _send_mail(
            sender,
            smtp,
            html_body,
            attachment,
            subject,
            recipients
        )


def _send_mail(
        sender,
        smtp,
        html_body,
        attachment,
        subject,
        recipients
):
    lg.log_info(f'Sending {subject} to {recipients} ...')
    smtp.sendmail(sender, recipients, _build_message(sender,
                                                     attachment,
                                                     html_body,
                                                     subject,
                                                     recipients))


def _build_message(sender, attachment, html_body, subject, recipients):
    msg = email.message.EmailMessage()
    msg['Subject'] = subject
    msg['From'] = sender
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
def _stmp_conn(sender, sender_pw):
    smtp = _open_connection()
    _login(smtp, sender, sender_pw)
    try:
        yield smtp
    finally:
        _close_connection(smtp)


def _login(smtp, sender, sender_pw):
    smtp.login(sender, sender_pw)


def _open_connection():
    lg.log_info('Opening SMTP connection ...')
    lg.log_info(f'{SMTP_SERV_HOST=}')
    lg.log_info(f'{SMTP_SERV_PORT=}')
    smtp = smtplib.SMTP(
        SMTP_SERV_HOST,
        SMTP_SERV_PORT,
    )
    smtp.ehlo()
    smtp.starttls(
        context=ssl.create_default_context()
    )
    smtp.ehlo()
    return smtp


def _close_connection(smtp):
    lg.log_info('Closing SMTP connection ...')
    smtp.quit()


SENDER_IDX = 1
SENDER_PW_IDX = 2
SUBJECT_IDX = 3
RECIPS_IDX = 4
BODY_IDX = 5


if __name__ == '__main__':
    if len(sys.argv) < 4:
        lg.log_info(f"Not enough arguments. Must supply - in this order - "
                    f"sender, sender password, subject, "
                    f"(comma-separated) list of recipients, and html body.")
        sys.exit(1)
    send_mail(
        sender=sys.argv[SENDER_IDX],
        sender_pw=sys.argv[SENDER_PW_IDX],
        subject=sys.argv[SUBJECT_IDX],
        recipients=sys.argv[RECIPS_IDX].split(','),
        html_body=sys.argv[BODY_IDX]
    )
