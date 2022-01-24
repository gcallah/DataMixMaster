"""
For sending messages to KouKou's Slack.
"""

import requests
import os

import json

SLACK_ALERTS_URL_PATH = os.getenv('SLACK_ALERTS_URL_PATH')
ALERTS_CHANNEL = 'C01QG461G1K'
SLACK_URL = f'https://hooks.slack.com/services/{SLACK_ALERTS_URL_PATH}'

POST_HDRS = {
    "Content-Type": "application/json",
    "Authorization": "Bearer xoxb-1262926457680-1852727814129-kIX7nOfNFIVmKtd0ewQ8VWMc",
}


def send_alert(msg: str):
    resp = requests.post(
        SLACK_URL,
        data=json.dumps({
            "channel": ALERTS_CHANNEL,
            "text": msg,
        }),
        headers=POST_HDRS,
    )

    print(f"Slack's response: {resp.text}")


if __name__ == '__main__':
    import sys
    send_alert(msg=sys.argv[1])
