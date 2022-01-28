"""
For sending messages to KouKou's Slack.
"""

import requests
import os
import json

import common.log as lg

SLACK_ALERTS_URL_PATH = os.getenv('SLACK_ALERTS_URL_PATH')
SLACK_URL = f'https://hooks.slack.com/services/{SLACK_ALERTS_URL_PATH}'

CHANNEL_KEY = 'channel'
CHANNEL_ID = 'C01QG461G1K'
MSG_KEY = 'text'

POST_HDRS = {
    "Content-Type": "application/json",
    "Authorization": "Bearer xoxb-1262926457680-1852727814129-kIX7nOfNFIVmKtd0ewQ8VWMc",
}

HTTP_OK = 200


def send_alert(msg: str):
    lg.log_info(f"Posting alert message to slack: {msg}")

    resp = requests.post(
        SLACK_URL,
        data=json.dumps({
            CHANNEL_KEY: CHANNEL_ID,
            MSG_KEY: msg,
        }),
        headers=POST_HDRS,
    )

    if resp.status_code != HTTP_OK:
        lg.log_info(
            f"Slack's response: {resp.status_code=} {resp.text=}"
        )


if __name__ == '__main__':
    import sys
    send_alert(msg=sys.argv[1])
