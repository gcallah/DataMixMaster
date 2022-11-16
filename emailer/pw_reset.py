"""
Code to send a password reset email.
"""

import os

import emailer.send as sm

PW_RESET_SENDER = os.getenv('PW_RESET_SENDER')
PW_RESET_SENDER_PW = os.getenv('PW_RESET_SENDER_PW')

BASE_URL = 'https://www.koukoudata.com/reset_password'
PW_RES_SUBJ = 'Reset Your KouKou Password'
# temporarily set a default to get through testing this:
SMTP_SERV_HOST = os.getenv('SMTP_SERV_HOST', 'smtp.office365.com')
print(f'{SMTP_SERV_HOST=}')


def send_pw_reset(
        reset_tok: str,
        user_email: str,
        tok_ttl_minutes: int
):
    if not PW_RESET_SENDER:
        raise ValueError(f'In send_pw_reset, no sender: {PW_RESET_SENDER=}')
    if not PW_RESET_SENDER_PW:
        raise ValueError(f'In send_pw_reset, no sender pw: '
                         '{PW_RESET_SENDER_PW=}')
    if not reset_tok:
        raise ValueError(f'In send_pw_reset, no reset token: {reset_tok=}')
    print('Sending password reset email.')
    sm.send_mail(smtp_serv_host=SMTP_SERV_HOST, sender=PW_RESET_SENDER,
                 sender_pw=PW_RESET_SENDER_PW, subject=PW_RES_SUBJ,
                 recipients=[user_email],
                 html_body=f"""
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
""")
