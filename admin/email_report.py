import backendcore.emailer.api_send as am


def send_report(report: str, report_nm: str, recipients: list):
    am.send_mail(
        to_emails=recipients,
        subject=report_nm,
        content=report
    )
