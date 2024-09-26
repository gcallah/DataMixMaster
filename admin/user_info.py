"""
Report on signed-up users.
"""
from datetime import date

from common.constants import STD_DATE_FORMAT

import admin.email_report as email_rep

import data.email_notify_db as en

FAILED_EXT_STATUS = 1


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
    return date.today().strftime(STD_DATE_FORMAT)


def _get_report():
    print("Assembling user info report ...")
    user_json = {}  # uam.get_all_users_json()
    if len(user_json) == 0:
        print("No users found.")
        return ''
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
