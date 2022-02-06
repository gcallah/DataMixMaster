# Copyright © 2021 API MixMaster LLC. All rights reserved.
"""
Contains methods for generating dataset pages.
"""

import os
import time
import pathlib
import dataset.data_set as ds
from pathlib import Path
import typing as typ

import common.html_out as html_out
import common.log as lg
import converters.convert as cvrt

from exceptions.exceptions import SubprocessError, UnknownSubprocessError
from dataset.data_set import DataSet
from api_server.req_handler import subproc_fetch


OUTPUT_DIR = os.getenv("OUTPUT_DIR")
HTML_TEMPLATES = os.getenv("HTML_TEMPLATES", default="./sfa/templates")

AQL_FILE_NM = 'SPEC_FILE_NM'
OUT_FILE = 'file_nm'
OUT_FILES = 'out_files'
OUTPUT_DIR_VAR_NM = 'OUTPUT_DIR'
HEAD = 'head'
LOGO_MENU = 'logo_menu'
DOWNLOAD = 'download'
DOWNLOAD_LINK_CLASS = "download_link"
MAX_RETRY = 4


def fetch_retry(env) -> typ.Optional[DataSet]:
    """
    Tries to fetch the DataSet for the state. If that fetch fails, wait, then
    try again. Each subsequent call, up to the max number of retries, we wait
    longer.
    """
    n = 0
    outfiles = env.get(OUT_FILES) or env.get(OUT_FILE)
    lg.log_info(f'Fetching DataSet: outfiles={outfiles}')
    while not (dset := _fetch(env)):
        if (n := n + 1) > MAX_RETRY:
            return None
        time.sleep(_sleep_period(n))
    return dset


def _sleep_period(n):
    return n ** 2 + 4


def _fetch(env):
    """
    Fetches DataSet. Logs and returns None if subprocess error is raised.
    """
    try:
        return subproc_fetch(env)
    except (SubprocessError, UnknownSubprocessError) as ex:
        lg.log_error(f'Exception: {ex.http_code} {ex.message=}.')
        return None


def get_includes() -> dict:
    """
    Read in all of our includes... this should go in html_out
    eventually!
    Return the text of all of them in dict.
    """
    incl_path = Path(HTML_TEMPLATES)
    head_path = incl_path / 'head.txt'
    logo_menu_path = incl_path / 'logo-menu.txt'
    incl_texts = dict()
    incl_texts[HEAD] = '\n' + head_path.read_text() + '\n'
    incl_texts[LOGO_MENU] = '\n' + logo_menu_path.read_text() + '\n'
    return incl_texts


def write_ds(
        dset: ds.DataSet,
        nm: str = None,
        outfiles: typ.List[pathlib.Path] = None,
        includes: typ.Dict[str, dict] = None):
    """
    Parameters
    ----------
    dset: The dataset to write to the output files.
    nm: The file name. **DEPRECATED**
    outfiles: The file paths to write to.
    includes: A dictionary includes for generating a ptml file.
    """
    incl_text = get_includes()
    if outfiles:
        for outfile in outfiles:
            _write_ds(dset, includes, outfile)
    else:
        _write_ds_fmt(dset, incl_text, nm, 'html')
        _write_ds_fmt(dset, incl_text, nm, 'csv')


def _write_ds(
        dset: ds.DataSet,
        incls: dict,
        outfile: pathlib.Path = None):
    nm, ext = outfile.name.split('.')
    if not outfile:
        outfile.mkdir()
    f_ds = cvrt.convert(dset=dset,
                        fmt=ext,
                        incls=incls,
                        download_btn=html_out.download(
                            'Download CSV', f'{nm}.csv',
                            attrs={html_out.CLASS: DOWNLOAD_LINK_CLASS}
                        ))
    outfile.write_text(f_ds)


def _write_ds_fmt(dset, incl_text, nm, fmt):
    output_dir = Path(OUTPUT_DIR)
    output_file = output_dir / f'{nm}.{fmt}'
    f_ds = cvrt.convert(dset=dset,
                        fmt=fmt,
                        page=_full_html_page(fmt),
                        head=incl_text[HEAD],
                        logo_menu=incl_text[LOGO_MENU],
                        download_btn=html_out.download(
                            'Download CSV', f'{nm}.csv',
                            attrs={html_out.CLASS: DOWNLOAD_LINK_CLASS}
                        ))
    if not os.path.isdir(output_dir):
        os.mkdir(output_dir)
    output_file.write_text(f_ds)


def _full_html_page(fmt: str) -> bool:
    return fmt in (cvrt.HTML, cvrt.PTML)
