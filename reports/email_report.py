
import emailer
import typing
import os


SENDER = os.getenv('SENDER')
SENDER_PW = os.getenv('SENDER_PW')


def send_report(report: str, report_nm: str, recipients: typing.List[str]):
    emailer.send_mail(
        sender=SENDER,
        sender_pw=SENDER_PW,
        subject=report_nm,
        recipients=recipients,
        attachment=report
    )
