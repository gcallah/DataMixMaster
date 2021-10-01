"""
Code to send a password reset email.
"""

import os
import emailer

PW_RESET_SENDER = os.getenv('PW_RESET_SENDER')
PW_RESET_SENDER_PW = os.getenv('PW_RESET_SENDER_PW')

BASE_URL = 'https://www.koukoudata.com/reset_password'
PW_RES_SUBJ = 'Password Reset'
SMTP_SERV_HOST = os.getenv('SMTP_SERV_HOST')


def send_pw_reset(user_id: int, reset_tok: str, user_email: str):
    emailer.send_mail(
        smtp_serv_host=SMTP_SERV_HOST,
        sender=PW_RESET_SENDER,
        sender_pw=PW_RESET_SENDER_PW,
        subject=PW_RES_SUBJ,
        recipients=[user_email],
        html_body=f"""
Follow this 
<a href="{BASE_URL}?id={user_id}&pw_reset_token={reset_tok}">link</a>
to reset your password.
""")
