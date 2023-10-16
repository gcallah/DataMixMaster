
"""
Place to see if (generic) inputs are valid.
Things like emails and urls.
NOT things like API records that are DMM specific.
"""

import validators as valid


def is_valid_url(url):
    print(valid)
    return valid.url(url)


def is_valid_email(email):
    return valid.email(email)
