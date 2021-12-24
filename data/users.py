import data.db_connect as dbc


SUCCESS = 0
EMAIL_EXISTS = -1


db_nm = dbc.use_testDB('userDB')
USER_COLLECT = 'users'
EMAIL = 'email'

dbc.connectDB()


def create_user(email: str, passwd: str):
    if user_exists(email):
        return EMAIL_EXISTS
    else:
        return SUCCESS


def user_exists(user_email: str):
    rec = dbc.fetch_one(db_nm, USER_COLLECT,
                        filters={EMAIL: user_email})
    print(f"{rec=}")
    return rec is not None
