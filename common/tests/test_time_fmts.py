"""
Copyright 2021 API MixMaster LLC. All rights reserved.

Test module for time_fmts.py.
"""
from random import choice

import common.time_fmts as tfmt

TEST_RUNS = 20
BIG_ENOUGH = 2

RAND_CHARS = ['a', 'v', '4', 'y', 'D', '#', '!', '0', 'W', 'A', 'm', '@', '3']


def test_good_date_code():
    for valid_char in tfmt.VALID_PERIODS:
        good_code = ''
        for i in range(tfmt.PERIOD_CHAR + BIG_ENOUGH):
            if i == tfmt.PERIOD_CHAR:
                next_char = valid_char
            else:
                next_char = choice(RAND_CHARS)
            good_code += next_char
        fmt = tfmt.get_date_fmt(good_code)
        assert isinstance(fmt, str)
        # Python format strings must start with %
        assert fmt[0] == '%'


def test_bad_date_code():
    for i in range(TEST_RUNS):
        bad_code = ''
        for rand_char in RAND_CHARS:
            while len(bad_code) < tfmt.PERIOD_CHAR + BIG_ENOUGH:
                next_char = choice(RAND_CHARS)
                if next_char in tfmt.VALID_PERIODS:
                    continue
                bad_code += next_char
            print(f"{bad_code=}")
            assert tfmt.get_date_fmt(bad_code) is None
