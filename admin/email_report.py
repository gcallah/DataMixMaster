
import emailer
import typing
import os


SENDER = os.getenv('REPORT_SENDER')
SENDER_PW = os.getenv('REPORT_SENDER_PW')
SMTP_SERV_HOST = os.getenv('REPORT_SMTP_SERV_HOST')


def send_report(report: str, report_nm: str, recipients: typing.List[str]):
    emailer.send_mail(
        smtp_serv_host=SMTP_SERV_HOST,
        sender=SENDER,
        sender_pw=SENDER_PW,
        subject=report_nm,
        recipients=recipients,
        attachment=report
    )
