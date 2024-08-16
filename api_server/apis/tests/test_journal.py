import pytest
import glob
import os

from werkzeug.datastructures import FileStorage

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
        assert jrnl.valid_file(f'filename.{ext}')

def test_get_file_base_simple():
    assert jrnl.get_file_base('simple.md') == 'simple'


def test_get_file_base_not_so_simple():
    assert jrnl.get_file_base('simple.txt.md') == 'simple.txt'


def test_get_file_base_even_less_simple():
    assert jrnl.get_file_base('simple.docx.2024.md') == 'simple.docx.2024'


def test_get_file_base_no_ext():
    assert jrnl.get_file_base('simple') == 'simple'



def test_valid_file():
    for ext in jrnl.get_valid_exts():
        assert jrnl.valid_file(f'filename.{ext}')


# I think we can assume none of the following will ever be valid.
RANDOM_EXTS = ['asdfgsd', '3qetrsfsdf', 'sfaw45w4a']


def test_invalid_file():
    for ext in RANDOM_EXTS:
        assert not jrnl.valid_file(f'filename.{ext}')


def test_parse_text_submission():
    assert jrnl.is_valid_sub({jrnl.TEXT: 'some text'}) == 'some text'


def test_parse_file_submission_no_file():
    with pytest.raises(ValueError):
        jrnl.is_valid_sub({})


def test_parse_file_submission_bad_file():
    with pytest.raises(ValueError):
        jrnl.is_valid_sub({}, 'bad_file.very_bad_ext')


A_GOOD_FILE = f'good_file.{jrnl.get_valid_exts()[0]}'


def test_parse_file_submission():
    assert jrnl.is_valid_sub({}, A_GOOD_FILE) is None


def test_process_file_docx():
    file = None
    with open(f'{jrnl.UPLOAD_DIR}/test_submissions/test.docx', 'rb') as file:
        TEST_FILE_OBJ_DOCX = FileStorage(file)
        assert jrnl.process_file(TEST_FILE_OBJ_DOCX)
    for tf in glob.glob(f'{jrnl.UPLOAD_DIR}/*test.docx'):
        os.remove(tf)


def test_process_file_md():
    file = None
    with open(f'{jrnl.UPLOAD_DIR}/test_submissions/test.md', 'rb') as file:
        TEST_FILE_OBJ_MD = FileStorage(file)
        assert jrnl.process_file(TEST_FILE_OBJ_MD)
    for tf in glob.glob(f'{jrnl.UPLOAD_DIR}/*test.md'):
        os.remove(tf)


def test_process_file_txt():
    file = None
    with open(f'{jrnl.UPLOAD_DIR}/test_submissions/test.txt', 'rb') as file:
        TEST_FILE_OBJ_TXT = FileStorage(file)
        assert jrnl.process_file(TEST_FILE_OBJ_TXT)
    for tf in glob.glob(f'{jrnl.UPLOAD_DIR}/*test.md'):
        os.remove(tf)  # .txt files will be saved as .md
    for tf in glob.glob(f'{jrnl.UPLOAD_DIR}/*test.txt'):
        os.remove(tf)  # but to be safe


def test_process_file_html():
    file = None
    with open(f'{jrnl.UPLOAD_DIR}/test_submissions/test.html', 'rb') as file:
        TEST_FILE_OBJ_HTML = FileStorage(file)
        assert jrnl.process_file(TEST_FILE_OBJ_HTML)
    for tf in glob.glob(f'{jrnl.UPLOAD_DIR}/*test.html'):
        os.remove(tf)
