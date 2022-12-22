"""
Code to send a password reset email.
"""

import os

import emailer.smtp_send as sm
import emailer.api_send as am

# right now, the mail method should be SMTP or API
SMTP = 'smtp'
API = 'api'
VALID_MAIL_METHODS = [SMTP, API]
MAIL_METHOD = os.getenv('MAIL_METHOD', API)
if MAIL_METHOD not in VALID_MAIL_METHODS:
    raise ValueError(f'Invalid mail method: {MAIL_METHOD}')
PW_RESET_SENDER = os.getenv('PW_RESET_SENDER')
PW_RESET_SENDER_PW = os.getenv('PW_RESET_SENDER_PW')
SMTP_SERV_HOST = os.getenv('SMTP_SERV_HOST')
SMTP_USER_NAME = os.getenv('SMTP_USER_NAME')

BASE_URL = 'https://www.koukoudata.com/reset_password'
PW_RES_SUBJ = 'Reset Your DataMixMaster Password'


def send_pw_reset(
        reset_tok: str,
        user_email: str,
        tok_ttl_minutes: int
):
    if not reset_tok:
        raise ValueError(f'In send_pw_reset, no reset token: {reset_tok=}')
    MESSAGE = f"""
<p>
  Hello,
</p>

<p>
  We recently received a request to reset your KouKou account password. Follow
  the link below to reset it. The link will expire after {tok_ttl_minutes}
  minutes.
</p>

<p>
  <a href="{BASE_URL}?id={user_email}&pw_reset_token={reset_tok}">
  Click here to reset your password.
  </a>
</p>

<p>
- The KouKou Team
</p>
"""
    print('Sending password reset email.')
    if MAIL_METHOD == SMTP:
        if not PW_RESET_SENDER_PW:
            raise ValueError('In send_pw_reset, no sender pw: '
                             + f'{PW_RESET_SENDER_PW=}')
        sm.send_mail(smtp_serv_host=SMTP_SERV_HOST, sender=PW_RESET_SENDER,
                     sender_pw=PW_RESET_SENDER_PW, subject=PW_RES_SUBJ,
                     recipients=[user_email],
                     html_body=MESSAGE)
    else:
        am.send_mail(to_emails=user_email, subject=PW_RES_SUBJ,
                     content=MESSAGE)
