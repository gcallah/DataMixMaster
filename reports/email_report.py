
import emailer
import typing


def send_report(report: str, report_nm: str, recipients: typing.List[str]):
    emailer.send_mail(report, report_nm, recipients)
