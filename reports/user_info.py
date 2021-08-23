"""
Report on signed-up users.

*** UNDER DEVELOPMENT -- NOT READY FOR PRODUCTION USE ***
"""
import sys

import common.log as lg
import user_auth as ua
import reports.email_report as email_rep

FAILED_EXT_STATUS = 1


def run():
    email_rep.send_report(report=get_report())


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


if __name__ == '__main__':
    run()
