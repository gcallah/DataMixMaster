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
import source.data_set as ds
import converters.ptml_conv as pconv
import source.api as api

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
                  pg.OUT_FILES: f'{PTML_DIR}/drtsclcc.ptml,{OUT_DIR}/drtsclcc.csv'}),
    Page(url_path='unrate.html',
         descr_nm='Unemployment Rate',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'old_col_nm': 'Unemployment Rate',
                  'new_col_nm': 'Percent',
                  'api_id': '0',
                  pg.OUT_FILES: f'{PTML_DIR}/unrate.ptml,{OUT_DIR}/unrate.csv'}),
    Page(url_path='u6rate.html',
         descr_nm='Total Unemployment Rate',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'col_nm': 'Percent',
                  'api_id': '44',
                  pg.OUT_FILES: f'{PTML_DIR}/u6rate.ptml,{OUT_DIR}/u6rate.csv'}),
    Page(url_path='ic4wsa.html',
         descr_nm='Initial Jobless Claims 4 week moving average',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '22',
                  'col_nm': 'Number',
                  pg.OUT_FILES: f'{PTML_DIR}/ic4wsa.ptml,{OUT_DIR}/ic4wsa.csv'}),
    Page(url_path='totci.html',
         descr_nm='Commercial Loans Held at Banks',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={
             pg.AQL_FILE_NM: 'sfa_fred.yaml',
             'api_id': '46',
             'old_col_nm': 'Commercial and Industrial Loans (Billions of USD)',
             'new_col_nm': 'Billions of U.S. Dollars',
             pg.OUT_FILES: f'{PTML_DIR}/totci.ptml,{OUT_DIR}/totci.csv'}),
    Page(url_path='houst.html',
         descr_nm='Housing Starts',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '47',
                  'old_col_nm': 'New Housing Units (In Thousands)',
                  'new_col_nm': 'Thousands of Units',
                  pg.OUT_FILES: f'{PTML_DIR}/houst.ptml,{OUT_DIR}/houst.csv'}),
    Page(url_path='ppiaco.html',
         descr_nm='US Producer Price Index',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '48',
                  'col_nm': 'Index 1982=100',
                  pg.OUT_FILES: f'{PTML_DIR}/ppiaco.ptml,{OUT_DIR}/ppiaco.csv'}),
    Page(url_path='indpro.html',
         descr_nm='US Industrial Production Index',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '49',
                  'col_nm': 'Index 2012=100',
                  pg.OUT_FILES: f'{PTML_DIR}/indpro.ptml,{OUT_DIR}/indpro.csv'}),
    Page(url_path='a191rl1q225sbea.html',
         descr_nm='Real Gross Domestic Product',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '56',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a191rl1q225sbea.ptml,{OUT_DIR}/a191rl1q225sbea.csv'}),
    Page(url_path='dpcerl1q225sbea.html',
         descr_nm='Real Personal Consumption Expenditures',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '57',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/dpcerl1q225sbea.ptml,{OUT_DIR}/dpcerl1q225sbea.csv'}),
    Page(url_path='dgdsrl1q225sbea.html',
         descr_nm='Real Personal Consumption Expenditures: Goods',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '58',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/dgdsrl1q225sbea.ptml,{OUT_DIR}/dgdsrl1q225sbea.csv'}),
    Page(url_path='ddurrl1q225sbea.html',
         descr_nm='Real Personal Consumption Expenditures: Durable Goods',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '59',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/ddurrl1q225sbea.ptml,{OUT_DIR}/ddurrl1q225sbea.csv'}),
    Page(url_path='dndgrl1q225sbea.html',
         descr_nm='Real Personal Consumption Expenditures: Non-Durable Goods',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '60',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/dndgrl1q225sbea.ptml,{OUT_DIR}/dndgrl1q225sbea.csv'}),
    Page(url_path='dserrl1q225sbea.html',
         descr_nm='Real Personal Consumption Expenditures: Services',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '61',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/dserrl1q225sbea.ptml,{OUT_DIR}/dserrl1q225sbea.csv'}),
    Page(url_path='a006rl1q225sbea.html',
         descr_nm='Real Gross Private Domestic Investment',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '62',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a006rl1q225sbea.ptml,{OUT_DIR}/a006rl1q225sbea.csv'}),
    Page(url_path='a007rl1q225sbea.html',
         descr_nm='Real Gross Private Domestic Investment: Fixed Investment',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '63',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a007rl1q225sbea.ptml,{OUT_DIR}/a007rl1q225sbea.csv'}),
    Page(url_path='a008rl1q225sbea.html',
         descr_nm='Real Gross Private Domestic Investment: Fixed Investment: '
                  'Nonresidential',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '64',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a008rl1q225sbea.ptml,{OUT_DIR}/a008rl1q225sbea.csv'}),
    Page(url_path='a009rl1q225sbea.html',
         descr_nm='Real Gross Private Domestic Investment: Fixed Investment: '
                  'Nonresidential: Structures',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '65',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILE: 'a009rl1q225sbea',
                  pg.OUT_FILES: f'{PTML_DIR}/a008rl1q225sbea.ptml,{OUT_DIR}/a008rl1q225sbea.csv'}),
    Page(url_path='y033rl1q225sbea.html',
         descr_nm='Real Gross Private Domestic Investment: Fixed Investment: '
                  'Nonresidential: Equipment',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '66',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/y033rl1q225sbea.ptml,{OUT_DIR}/y033rl1q225sbea.csv'}),
    Page(url_path='y001rl1q225sbea.html',
         descr_nm='Real Gross Private Domestic Investment: Fixed Investment: '
                  'Nonresidential: Intellectual Property Products',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '67',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILE: 'y001rl1q225sbea',
                  pg.OUT_FILES: f'{PTML_DIR}/y001rl1q225sbea.ptml,{OUT_DIR}/y001rl1q225sbea.csv'}),
    Page(url_path='a011rl1q225sbea.html',
         descr_nm='Real Gross Private Domestic Investment: Fixed Investment: Residential',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '68',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a011rl1q225sbea.ptml,{OUT_DIR}/a011rl1q225sbea.csv'}),
    Page(url_path='a020rl1q158sbea.html',
         descr_nm='Real Exports of Goods and Services',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '69',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a020rl1q158sbea.ptml,{OUT_DIR}/a020rl1q158sbea.csv'}),
    Page(url_path='a253rl1q225sbea.html',
         descr_nm='Real Exports of Goods',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '70',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a253rl1q225sbea.ptml,{OUT_DIR}/a253rl1q225sbea.csv'}),
    Page(url_path='a646rl1q225sbea.html',
         descr_nm='Real Exports of Services',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '71',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a646rl1q225sbea.ptml,{OUT_DIR}/a646rl1q225sbea.csv'}),
    Page(url_path='a021rl1q158sbea.html',
         descr_nm='Real Imports of Goods and Services',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '72',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a021rl1q158sbea.ptml,{OUT_DIR}/a021rl1q158sbea.csv'}),
    Page(url_path='a255rl1q225sbea.html',
         descr_nm='Real Imports of Goods',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '73',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a255rl1q225sbea.ptml,{OUT_DIR}/a255rl1q225sbea.csv'}),
    Page(url_path='a656rl1q225sbea.html',
         descr_nm='Real Imports of Services',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '74',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a656rl1q225sbea.ptml,{OUT_DIR}/a656rl1q225sbea.csv'}),
    Page(url_path='a822rl1q225sbea.html',
         descr_nm='Real Government Consumption Expenditures and Gross '
                  'Investment',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '75',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a822rl1q225sbea.ptml,{OUT_DIR}/a822rl1q225sbea.csv'}),
    Page(url_path='a823rl1q225sbea.html',
         descr_nm='Real Government Consumption Expenditures and Gross '
                  'Investment: Federal',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '76',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a823rl1q225sbea.ptml,{OUT_DIR}/a823rl1q225sbea.csv'}),
    Page(url_path='a824rl1q225sbea.html',
         descr_nm='Real Government Consumption Expenditures and Gross '
                  'Investment: Federal: National Defense',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '77',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a824rl1q225sbea.ptml,{OUT_DIR}/a824rl1q225sbea.csv'}),
    Page(url_path='a825rl1q225sbea.html',
         descr_nm='Real Government Consumption Expenditures and Gross '
                  'Investment: Federal: Nondefense',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '78',
                  'old_col_nm': APIs['78'][ds.RENAME_COLS]['value'],
                  'new_col_nm': 'Percent Change from Preceding Period, '
                                'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a825rl1q225sbea.ptml,{OUT_DIR}/a825rl1q225sbea.csv'}),
    Page(url_path='a829rl1q225sbea.html',
         descr_nm='Real Government Consumption Expenditures and Gross '
                  'Investment: State and Local',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '79',
                  'old_col_nm': APIs['79'][ds.RENAME_COLS]['value'],
                  'new_col_nm': 'Percent Change from Preceding Period, '
                                'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a829rl1q225sbea.ptml,{OUT_DIR}/a829rl1q225sbea.csv'}),
    Page(url_path='a191rp1q027sbea.html',
         descr_nm='Gross Domestic Product',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '80',
                  'old_col_nm': APIs['80'][ds.RENAME_COLS]['value'],
                  'new_col_nm': 'Percent Change from Preceding Period, '
                                'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a191rp1q027sbea.ptml,{OUT_DIR}/a191rp1q027sbea.csv'}),
    Page(url_path='tsa.html',
         descr_nm='TSA checkpoint travel data',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={'api_ids': '50',
                  pg.OUT_FILES: f'{PTML_DIR}/tsa.ptml,{OUT_DIR}/tsa.csv',
                  api.USE_INACT_APIS_STR: 'True'}),
    Page(url_path='exhoslusm495s.html',
         descr_nm='Existing Home Sales',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'exhoslusm495s.yaml',
                  pg.OUT_FILES: f'{PTML_DIR}/exhoslusm495s.ptml,{OUT_DIR}/exhoslusm495s.csv'}),
    Page(url_path='totalsa.html',
         descr_nm='Vehicle Sales',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '53',
                  'old_col_nm': 'Number of Vehicle Sales (In Millions)',
                  'new_col_nm': 'Millions of Units',
                  pg.OUT_FILES: f'{PTML_DIR}/totalsa.ptml,{OUT_DIR}/totalsa.csv'}),
    Page(url_path='mrtssm44x72uss.html',
         descr_nm='Retail and Food Sales',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={
             pg.AQL_FILE_NM: 'sfa_fred.yaml',
             'api_id': '54',
             'old_col_nm': 'Retail Trade and Food Services Sales (In Millions)',
             'new_col_nm': 'Millions of Dollars',
             pg.OUT_FILES: f'{PTML_DIR}/mrtssm44x72uss.ptml,{OUT_DIR}/mrtssm44x72uss.csv'}),
    Page(url_path='vacc_doses.html',
         descr_nm='Vaccine Doses Administered',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'vacc_doses.yaml',
                  pg.OUT_FILES: f'{PTML_DIR}/vacc_doses.ptml,{OUT_DIR}/vacc_doses.csv',
                  api.USE_INACT_APIS_STR: 'True'}),
    Page(url_path='opentable.html',
         descr_nm='Open Table seated diners data series',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'opentable.yaml',
                  'api_id': '51',
                  pg.OUT_FILES: f'{PTML_DIR}/opentable.ptml,{OUT_DIR}/opentable.csv'}),
    Page(url_path='employment.html',
         descr_nm='Employment levels relative to Jan 4-31 2020',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'employment.yaml',
                  'api_id': '81',
                  pg.OUT_FILES: f'{PTML_DIR}/employment.ptml,{OUT_DIR}/employment.csv'}),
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
