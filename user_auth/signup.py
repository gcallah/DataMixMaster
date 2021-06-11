from data import db_builder

EMAIL = 'email'
PASSWORD = 'password'
FIRST_NAME = 'first_name'
LAST_NAME = 'last_name'


def handle_signup_req(request):
    """
    Handles request to signup a user.
    """
    req_body = request.json
    db_builder.add_user(
        email=req_body.get(EMAIL),
        password=req_body.get(PASSWORD),
        first_name=req_body.get(FIRST_NAME),
        last_name=req_body.get(LAST_NAME))
    api_key = db_builder.generate_new_key(
        email=req_body.get(EMAIL),
        password=req_body.get(PASSWORD)
    )
    return api_key
