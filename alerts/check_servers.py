"""
Module for checking our servers for anything alert-worthy.
"""

import os

USR = 'user'
PW_EVAR = 'pw_env_var'

AFRICA_SERV = 'africa'
SFA_SERV = 'sfa'
WEB_BE_SERV = 'web_backend'
REMOTE_VENV = 'remote_venv'


SERVERS = {
    AFRICA_SERV: {
        USR: "athenakoukou",
        PW_EVAR: "AFRICA_PW",
        REMOTE_VENV: "Africa_venv"
    },
    WEB_BE_SERV: {
        USR: "athenakoukou",
        PW_EVAR: "WEB_BACKEND_PW",
        REMOTE_VENV: "APIMM_prod"
    },
#    SFA_SERV: {
#        USR: "sfa",
#        PW_EVAR: "SFA_PW",
#        RVENV_WRAP_DIR: '',
#    },
}


def check():
    """
    Checks our servers' logs for errors (or other other problems) and sends
    alerts to our organization if any errors are present.
    """
    for server, login_info in SERVERS.items():
        subprocess.run(
            ['server_connect.sh',
             login_info[USR],
             os.getenv(login_info[PW_EVAR]),
             login_info[REMOTE_VENV]]
        )


if __name__ == '__main__':
    check()
