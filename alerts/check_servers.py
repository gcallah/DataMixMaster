"""
Module for checking our servers for anything alert-worthy.
"""

import os
import subprocess

USR = 'user'
PW_EVAR = 'pw_env_var'

AFRICA_SERV = 'africa'
SFA_SERV = 'sfa'
WEB_BE_SERV = 'web_backend'
REMOTE_VENV = 'remote_venv'
REMOTE_VENV_WRAP = 'remote_venv_wrapper'
REMOTE_HOME = 'remote_home'

ERR_CHECK_SSH_SCRIPT = os.getenv('ERR_CHECK_SSH_SCRIPT')


SERVERS = {
    AFRICA_SERV: {
        USR: "athenakoukou",
        PW_EVAR: "AFRICA_PW",
        REMOTE_VENV: "Africa_venv",
        REMOTE_HOME: "/home/athenakoukou/AfricaDashboard",
    },
    WEB_BE_SERV: {
        USR: "athenakoukou",
        PW_EVAR: "WEB_BACKEND_PW",
        REMOTE_VENV: "APIMM_prod",
        REMOTE_HOME: "/home/athenakoukou/APIMixMasterProd",
    },
    SFA_SERV: {
        USR: "sfadashboard",
        PW_EVAR: "SFA_PW",
        REMOTE_VENV: 'APIMM_venv',
        REMOTE_HOME: "/home/sfadashboard/APIMixMaster",
    },
}


def check():
    """
    Checks our servers' logs for errors (or other other problems) and sends
    alerts to our organization if any errors are present.
    """
    for server_nm, login_info in SERVERS.items():
        subprocess.run(
            [ERR_CHECK_SSH_SCRIPT,
             login_info[USR],
             os.getenv(login_info[PW_EVAR]),
             login_info[REMOTE_VENV],
             server_nm,
             login_info[REMOTE_HOME]],
        )


if __name__ == '__main__':
    check()
