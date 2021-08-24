"""
Report on signed-up users.

*** UNDER DEVELOPMENT -- NOT READY FOR PRODUCTION USE ***
"""
from datetime import date
import sys

import common.log as lg
import user_auth as ua
import reports.email_report as email_rep
import data.email_notify_db as en

FAILED_EXT_STATUS = 1
DATE_FMT = '%Y-%m-%d'


def run():
    """
    Generates report on user stats. Emails to recipient list.
    """
    email_rep.send_report(
        report=_get_report(),
        report_nm=f'User Report {_todays_date_fmt()}',
        recipients=_get_recipients(),
    )


def _get_recipients():
    return en.get_user_info_recipients()


def _todays_date_fmt():
    # todo: put in time format module
    return date.today().strftime(DATE_FMT)


def _get_report():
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


if __name__ == '__main__':
    run()
