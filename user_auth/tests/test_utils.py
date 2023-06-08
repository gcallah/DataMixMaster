from datetime import datetime

import user_auth.utils as utl


def test_gen_salt():
    assert isinstance(utl.gen_salt(), str)


def test_now():
    assert isinstance(utl.now(), datetime)

