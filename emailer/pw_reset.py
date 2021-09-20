"""
Code to send a password reset email.
"""

import emailer

BASE_URL = 'https://www.koukoudata.com/reset_password'
PW_RES_SUBJ = 'Password Reset'


def send_pw_reset(user_id: int, reset_tok: str, user_email: str):
    emailer.send_mail(
        subject=PW_RES_SUBJ,
        recipients=[user_email],
        html_body=f"""
Follow this 
<a href="{BASE_URL}?id={user_id}&pw_reset_token={reset_tok}">link</a>
to reset your password.
""")
