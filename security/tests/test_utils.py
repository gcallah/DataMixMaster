from datetime import datetime

import security.utils as utl


def test_gen_salt():
    assert isinstance(utl.gen_salt(), str)


def test_now():
    assert isinstance(utl.now(), datetime)

