"""
For sending messages to KouKou's Slack.
"""

import requests

import json

SLACK_URL = 'https://hooks.slack.com/services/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'

POST_DATA = {"channel": "C01QG461G1K", "text":  "Test"}

POST_HDRS = {
    "Content-Type": "application/json",
    "Authorization": "Bearer xoxb-1262926457680-1852727814129-kIX7nOfNFIVmKtd0ewQ8VWMc",
}

r = requests.post(
    SLACK_URL,
    data=json.dumps(POST_DATA),
    headers=POST_HDRS,
)

print(f'{r.text=}')
