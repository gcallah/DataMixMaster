from data import db_builder
from exceptions.exceptions import InvalidSignupException

EMAIL = 'email'
PASSWORD = 'password'
FIRST_NAME = 'first_name'
LAST_NAME = 'last_name'

API_TOKEN = 'api_token'


def handle_signup_req(request):
    """
    Handles request to signup a user.
    """
    req_body = request.json
    if not db_builder.add_user(
            email=req_body.get(EMAIL),
            password=req_body.get(PASSWORD),
            first_name=req_body.get(FIRST_NAME),
            last_name=req_body.get(LAST_NAME)):
        # todo: add more detailed error message info
        raise InvalidSignupException("Sign up failed.")
    api_key = db_builder.generate_new_key(
        email=req_body.get(EMAIL),
        password=req_body.get(PASSWORD)
    )
    return {API_TOKEN: api_key}
