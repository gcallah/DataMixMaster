# Copyright © 2021 API MixMaster LLC. All rights reserved.
"""
Writes all pages for our Africa Dashboard.

Attributes
----------
Page: namedtuple
    Contains data about the page to be generated:
        url_path - the name of the page's url
        descr_nm - the page link's text
        dir - if the page serves as a directory of other pages, this will be
              a list of pages.
        dir_links_file - if not null, the path to the include file with links
                         to other pages
        script - if not null, the name of the shell script to call to generate
                 the page
        add_env - dict of vars to add to script's env
"""
import json
import os
import subprocess

from collections import namedtuple
from pathlib import Path

from common.html_out import div, link, par
from data import api_db as adb
import scripts.page_gen as pg
import converters.ptml_conv as pconv

OUT_DIR = Path(os.getenv("OUT_DIR"))
PTML_DIR = os.getenv(
    "PTML_DIR", default=f"{OUT_DIR.absolute()}/html_src"
)
TEMPLATES_DIR = os.getenv(
    "TEMPLATES_DIR", default=f"{OUT_DIR.absolute()}/templates"
)
Page = namedtuple('Page', ['url_path',
                           'descr_nm',
                           'dir',
                           'dir_links_file',
                           'script',
                           'add_env'])
APIs = adb.get_apis(active_only=True)

LIB = [
    Page(url_path='drtscilm.html',
         descr_nm='Senior Loan Officer Opinion Survey - Commercial Loans '
                  '- Large and Middle-Market Firms',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'col_nm': 'Percent',
                  'api_id': '42',
                  pg.OUT_FILES: f'{PTML_DIR}/drtscilm.ptml,{OUT_DIR}/drtscilm.csv'}),
    Page(url_path='drtscis.html',
         descr_nm='Senior Loan Officer Opinion Survey - Commercial Loans '
                  '- Small Firms',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'col_nm': 'Percent',
                  'api_id': '43',
                  pg.OUT_FILES: f'{PTML_DIR}/drtscis.ptml,{OUT_DIR}/drtscis.csv'}),
    Page(url_path='drtsclcc.html',
         descr_nm='Senior Loan Officer Opinion Survey - Consumer Loans',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'col_nm': 'Percent',
                  'api_id': '33',
                  pg.OUT_FILES: f'{PTML_DIR}/drtsclcc.ptml,{OUT_DIR}/drtsclcc.csv'})
]


MAIN_PAGE = Page(
    url_path='index.html',
    descr_nm=None,
    dir=LIB,
    dir_links_file=Path(TEMPLATES_DIR) / 'main_links.txt',
    script=None,
    add_env=None
)


def main():
    """
    Fetches data for and writes all sfa pages.
    """
    make_dir_incls(MAIN_PAGE)


def make_dir_incls(page):
    """
    Writes include file with links to child pages. Then do the same for the
    child pages.
    """
    if page.script:
        call_script(page)
    elif page.dir:
        write_dir(page)


def write_dir(page):
    write_links(page)
    for page in page.dir:
        make_dir_incls(page)


def write_links(page):
    txt = get_links(page)
    page.dir_links_file.write_text(txt)


def get_links(page):
    """
    Makes the HTML to link to the child pages.
    """
    txt = ''
    for p in page.dir:
        txt += get_link(p)
    txt = div(txt, class_='row')
    return txt


def get_link(page: Page):
    txt = page.descr_nm
    txt = link(txt, dest=page.url_path, attrs={'class': 'section'})
    txt = par(txt)
    return div(txt, class_='column')


def call_script(page: Page):
    env = os.environ.copy()
    if page.add_env:
        env.update(page.add_env)
    env = _env_add_includes(env)
    subprocess.run([page.script.absolute()],
                   env=env)


def _env_add_includes(env) -> dict:
    env[pconv.INCLS] = json.dumps({
        pconv.HEAD_INCLS: ['head.txt'],
        pconv.PRE_TBL_INCLS: ['sidebar.txt'],
    })
    return env


if __name__ == '__main__':
    main()
