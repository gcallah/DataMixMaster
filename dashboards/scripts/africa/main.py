# Copyright © 2021 API MixMaster LLC. All rights reserved.
"""
Writes all pages for our Africa Dashboard.

Attributes
----------
Page: namedtuple
    Contains data about the page to be generated:
        descr_nm - the page link's text
        script - if not null, the name of the shell script to call to generate
                 the page
        add_env - dict of vars to add to script's env
"""
import json
import os
import subprocess

from collections import namedtuple
from pathlib import Path

import dashboards.scripts.page_gen as pg
import converters.ptml_conv as pconv

AFRICA_DIR = Path(os.getenv("AFRICA_DIR"))
PTML_DIR = os.getenv(
    "PTML_DIR", default=f"{AFRICA_DIR.absolute()}/html_src"
)
TEMPLATES_DIR = os.getenv(
    "TEMPLATES_DIR", default=f"{AFRICA_DIR.absolute()}/templates"
)
Page = namedtuple('Page', ['descr_nm',
                           'script',
                           'add_env'])


def _outfiles(base_file_nm):
    ptml_file = f'{PTML_DIR}/{base_file_nm}.ptml'
    csv_file = f'{AFRICA_DIR}/{base_file_nm}.csv'
    return f'{ptml_file},{csv_file}'


AFRICA_OUT_DIR = AFRICA_DIR


LIB = [
    Page(descr_nm='Exports of Goods and Services',
         script=Path('../standard.sh'),
         add_env={
            pg.AQL_FILE_NM: 'africa_exp.yaml',
            pg.OUT_FILES: _outfiles('exports'),
         }),
    Page(descr_nm='Exchange Rates',
         script=Path('../standard.sh'),
         add_env={
            pg.AQL_FILE_NM: 'africa_exch.yaml',
            pg.OUT_FILES: _outfiles('exchange_rates'),
         }),
    Page(descr_nm='Per Capita GNI',
         script=Path('../standard.sh'),
         add_env={
            pg.AQL_FILE_NM: 'africa_cap_gni.yaml',
            pg.OUT_FILES: _outfiles('cap_gni'),
         }),
    Page(descr_nm='GDP Growth',
         script=Path('../standard.sh'),
         add_env={
            pg.AQL_FILE_NM: 'africa_gdp_growth.yaml',
            pg.OUT_FILES: _outfiles('gdp_growth'),
         }),
    Page(descr_nm='Inflation Rates',
         script=Path('../standard.sh'),
         add_env={
            pg.AQL_FILE_NM: 'africa_inflation.yaml',
            pg.OUT_FILES: _outfiles('inflation'),
         }),
    Page(descr_nm='Literacy Rates',
         script=Path('../standard.sh'),
         add_env={
            pg.AQL_FILE_NM: 'africa_oda_gni.yaml',
            pg.OUT_FILES: _outfiles('oda_gni'),
         })
]


def main():
    """
    Fetches data for and writes all africa pages.
    """
    for page in LIB:
        call_script(page)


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
