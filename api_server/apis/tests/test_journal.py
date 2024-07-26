import pytest

import api_server.apis.journal as jrnl


def test_get_file_ext_simple():
    assert jrnl.get_file_ext('simple.txt') == 'txt'


def test_get_file_ext_not_so_simple():
    assert jrnl.get_file_ext('simple.txt.docx') == 'docx'


def test_get_file_ext_even_less_simple():
    assert jrnl.get_file_ext('simple.txt.20240101.docx') == 'docx'


def test_get_file_ext_missing():
    assert jrnl.get_file_ext('simple') is None


def test_valid_file():
    for ext in jrnl.get_valid_exts():
        assert jrnl.valid_file('filename.' + ext)


def test_valid_file():
    for ext in jrnl.get_valid_exts():
        assert jrnl.valid_file('filename.' + ext)


# I think we can assume none of the following will ever be valid.
RANDOM_EXTS = ['asdfgsd', '3qetrsfsdf', 'sfaw45w4a']


def test_invalid_file():
    for ext in RANDOM_EXTS:
        assert not jrnl.valid_file('filename.' + ext)


def test_parse_text_submission():
    assert jrnl.is_valid_sub({jrnl.TEXT_ENTRY: 'some text'}) == 'some text'


def test_parse_file_submission_no_file():
    with pytest.raises(ValueError):
        jrnl.is_valid_sub({})


def test_parse_file_submission_bad_file():
    with pytest.raises(ValueError):
        jrnl.is_valid_sub({}, 'bad_file.very_bad_ext')


A_GOOD_FILE = f'good_file.{jrnl.get_valid_exts()[0]}'


def test_parse_file_submission():
    jrnl.is_valid_sub({}, A_GOOD_FILE)


@pytest.mark.skip('Need more work to figure out how to test this one!')
def test_process_file():
    assert jrnl.process_file(jrnl.TEST_FILE_OBJ)
