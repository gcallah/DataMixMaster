# Copyright © 2021 API MixMaster LLC. All rights reserved.
"""
** NOT READY FOR PROD USE**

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

AFRICA_DIR = Path(os.getenv("AFRICA_DIR"))
PTML_DIR = os.getenv(
    "PTML_DIR", default=f"{AFRICA_DIR.absolute()}/html_src"
)
TEMPLATES_DIR = os.getenv(
    "TEMPLATES_DIR", default=f"{AFRICA_DIR.absolute()}/templates"
)
Page = namedtuple('Page', ['url_path',
                           'descr_nm',
                           'dir',
                           'dir_links_file',
                           'script',
                           'add_env'])
APIs = adb.get_apis(active_only=True)

AFRICA_OUT_DIR = AFRICA_DIR

LIB = [
    Page(url_path='exports.html',
         descr_nm='Exports of Goods and Services',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'africa_exp.yaml',
                  pg.OUT_FILES: f'{PTML_DIR}/exports.ptml,{AFRICA_DIR}/exports.csv',
                  pg.OUTPUT_DIR_VAR_NM: AFRICA_OUT_DIR}),
    Page(url_path='exchange_rates.html',
         descr_nm='Exchange Rates',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'africa_exch.yaml',
                  pg.OUT_FILE: 'exchange_rates',
                  pg.OUTPUT_DIR_VAR_NM: AFRICA_OUT_DIR}),
    Page(url_path='cap_gni.html',
         descr_nm='Per Capita GNI',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'africa_cap_gni.yaml',
                  pg.OUT_FILE: 'cap_gni',
                  pg.OUTPUT_DIR_VAR_NM: AFRICA_OUT_DIR}),
    Page(url_path='gdp_growth.html',
         descr_nm='GDP Growth',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'africa_gdp_growth.yaml',
                  pg.OUT_FILE: 'gdp_growth',
                  pg.OUTPUT_DIR_VAR_NM: AFRICA_OUT_DIR}),
    Page(url_path='inflation.html',
         descr_nm='Inflation Rates',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'africa_inflation.yaml',
                  pg.OUT_FILE: 'inflation',
                  pg.OUTPUT_DIR_VAR_NM: AFRICA_OUT_DIR}),
    Page(url_path='literacy.html',
         descr_nm='Literacy Rates',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'africa_literacy.yaml',
                  pg.OUT_FILE: 'literacy',
                  pg.OUTPUT_DIR_VAR_NM: AFRICA_OUT_DIR})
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
