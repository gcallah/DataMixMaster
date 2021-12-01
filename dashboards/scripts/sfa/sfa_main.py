# Copyright © 2021 API MixMaster LLC. All rights reserved.
"""
Writes all pages for the Structured Finance Association.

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
import os
import subprocess

from collections import namedtuple
from pathlib import Path

import source.api as api
import dashboards.scripts.page_gen as pg
from common.html_out import div, link, par
from data import api_db as adb
from common.params import API_IDS
from source.data_set import RENAME_COLS

SFA_DIR = Path(os.getenv("SFA_DIR"))
TEMPLATES_DIR = os.getenv("TEMPLATES_DIR", default="../../sfa/templates")
Page = namedtuple('Page', ['url_path',
                           'descr_nm',
                           'dir',
                           'dir_links_file',
                           'script',
                           'add_env'])
APIs = adb.get_apis(active_only=True)


SL_LIB = [
    Page(url_path='covid_unemp/index.html',
         descr_nm='Covid Unemployment Data by State',
         dir=None,
         dir_links_file=None,
         script=Path('covid_unemp.sh'),
         add_env={api.USE_INACT_APIS_STR: 'True'}),
    Page(url_path='hmda/index.html',
         descr_nm='HMDA by State, Sex, and Race',
         dir=None,
         dir_links_file=None,
         script=Path('hmda.sh'),
         add_env={api.USE_INACT_APIS_STR: 'True'})
]
NL_MM = 'nl_mm'
NL_MM_OUT_DIR = SFA_DIR / NL_MM
NL_MM_LIB = [
    Page(url_path='drtscilm.html',
         descr_nm='Senior Loan Officer Opinion Survey - Commercial Loans '
                  '- Large and Middle-Market Firms',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'col_nm': 'Percent',
                  'api_id': '42',
                  pg.OUT_FILE: 'drtscilm',
                  pg.OUTPUT_DIR_VAR_NM: NL_MM_OUT_DIR}),
    Page(url_path='drtscis.html',
         descr_nm='Senior Loan Officer Opinion Survey - Commercial Loans '
                  '- Small Firms',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'col_nm': 'Percent',
                  'api_id': '43',
                  pg.OUT_FILE: 'drtscis',
                  pg.OUTPUT_DIR_VAR_NM: NL_MM_OUT_DIR}),
    Page(url_path='drtsclcc.html',
         descr_nm='Senior Loan Officer Opinion Survey - Consumer Loans',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'col_nm': 'Percent',
                  'api_id': '33',
                  pg.OUT_FILE: 'drtsclcc',
                  pg.OUTPUT_DIR_VAR_NM: NL_MM_OUT_DIR}),
    Page(url_path='unrate.html',
         descr_nm='Unemployment Rate',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'old_col_nm': 'Unemployment Rate',
                  'new_col_nm': 'Percent',
                  'api_id': '0',
                  pg.OUT_FILE: 'unrate',
                  pg.OUTPUT_DIR_VAR_NM: NL_MM_OUT_DIR}),
    Page(url_path='u6rate.html',
         descr_nm='Total Unemployment Rate',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'col_nm': 'Percent',
                  'api_id': '44',
                  pg.OUT_FILE: 'u6rate',
                  pg.OUTPUT_DIR_VAR_NM: NL_MM_OUT_DIR}),
    Page(url_path='ic4wsa.html',
         descr_nm='Initial Jobless Claims 4 week moving average',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '22',
                  'col_nm': 'Number',
                  pg.OUT_FILE: 'ic4wsa',
                  pg.OUTPUT_DIR_VAR_NM: NL_MM_OUT_DIR}),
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
             pg.OUT_FILE: 'totci',
             pg.OUTPUT_DIR_VAR_NM: NL_MM_OUT_DIR}),
    Page(url_path='houst.html',
         descr_nm='Housing Starts',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '47',
                  'old_col_nm': 'New Housing Units (In Thousands)',
                  'new_col_nm': 'Thousands of Units',
                  pg.OUT_FILE: 'houst',
                  pg.OUTPUT_DIR_VAR_NM: NL_MM_OUT_DIR}),
    Page(url_path='ppiaco.html',
         descr_nm='US Producer Price Index',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '48',
                  'col_nm': 'Index 1982=100',
                  pg.OUT_FILE: 'ppiaco',
                  pg.OUTPUT_DIR_VAR_NM: NL_MM_OUT_DIR}),
    Page(url_path='indpro.html',
         descr_nm='US Industrial Production Index',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '49',
                  'col_nm': 'Index 2012=100',
                  pg.OUT_FILE: 'indpro',
                  pg.OUTPUT_DIR_VAR_NM: NL_MM_OUT_DIR}),
    Page(url_path='a191rl1q225sbea.html',
         descr_nm='Real Gross Domestic Product',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '56',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILE: 'a191rl1q225sbea',
                  pg.OUTPUT_DIR_VAR_NM: NL_MM_OUT_DIR}),
    Page(url_path='dpcerl1q225sbea.html',
         descr_nm='Real Personal Consumption Expenditures',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '57',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILE: 'dpcerl1q225sbea',
                  pg.OUTPUT_DIR_VAR_NM: NL_MM_OUT_DIR}),
    Page(url_path='dgdsrl1q225sbea.html',
         descr_nm='Real Personal Consumption Expenditures: Goods',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '58',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILE: 'dgdsrl1q225sbea',
                  pg.OUTPUT_DIR_VAR_NM: NL_MM_OUT_DIR}),
    Page(url_path='ddurrl1q225sbea.html',
         descr_nm='Real Personal Consumption Expenditures: Goods',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '59',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILE: 'ddurrl1q225sbea',
                  pg.OUTPUT_DIR_VAR_NM: NL_MM_OUT_DIR}),
    Page(url_path='dndgrl1q225sbea.html',
         descr_nm='Real Personal Consumption Expenditures: Goods',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '60',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILE: 'dndgrl1q225sbea',
                  pg.OUTPUT_DIR_VAR_NM: NL_MM_OUT_DIR}),
    Page(url_path='dserrl1q225sbea.html',
         descr_nm='Real Personal Consumption Expenditures: Services',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '61',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILE: 'dserrl1q225sbea',
                  pg.OUTPUT_DIR_VAR_NM: NL_MM_OUT_DIR}),
    Page(url_path='a006rl1q225sbea.html',
         descr_nm='Real Gross Private Domestic Investment',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '62',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILE: 'a006rl1q225sbea',
                  pg.OUTPUT_DIR_VAR_NM: NL_MM_OUT_DIR}),
    Page(url_path='a007rl1q225sbea.html',
         descr_nm='Real Gross Private Domestic Investment: Fixed Investment',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '63',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILE: 'a007rl1q225sbea',
                  pg.OUTPUT_DIR_VAR_NM: NL_MM_OUT_DIR}),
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
                  pg.OUT_FILE: 'a008rl1q225sbea',
                  pg.OUTPUT_DIR_VAR_NM: NL_MM_OUT_DIR}),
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
                  pg.OUTPUT_DIR_VAR_NM: NL_MM_OUT_DIR}),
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
                  pg.OUT_FILE: 'y033rl1q225sbea',
                  pg.OUTPUT_DIR_VAR_NM: NL_MM_OUT_DIR}),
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
                  pg.OUTPUT_DIR_VAR_NM: NL_MM_OUT_DIR}),
    Page(url_path='a011rl1q225sbea.html',
         descr_nm='Real Gross Private Domestic Investment: Fixed Investment: '
                  'Residential',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '68',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILE: 'a011rl1q225sbea',
                  pg.OUTPUT_DIR_VAR_NM: NL_MM_OUT_DIR}),
    Page(url_path='a020rl1q158sbea.html',
         descr_nm='Real Exports of Goods and Services',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '69',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILE: 'a020rl1q158sbea',
                  pg.OUTPUT_DIR_VAR_NM: NL_MM_OUT_DIR}),
    Page(url_path='a253rl1q225sbea.html',
         descr_nm='Real Exports of Goods',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '70',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILE: 'a253rl1q225sbea',
                  pg.OUTPUT_DIR_VAR_NM: NL_MM_OUT_DIR}),
    Page(url_path='a646rl1q225sbea.html',
         descr_nm='Real Exports of Services',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '71',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILE: 'a646rl1q225sbea',
                  pg.OUTPUT_DIR_VAR_NM: NL_MM_OUT_DIR}),
    Page(url_path='a021rl1q158sbea.html',
         descr_nm='Real Imports of Goods and Services',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '72',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILE: 'a021rl1q158sbea',
                  pg.OUTPUT_DIR_VAR_NM: NL_MM_OUT_DIR}),
    Page(url_path='a255rl1q225sbea.html',
         descr_nm='Real Imports of Goods',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '73',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILE: 'a255rl1q225sbea',
                  pg.OUTPUT_DIR_VAR_NM: NL_MM_OUT_DIR}),
    Page(url_path='a656rl1q225sbea.html',
         descr_nm='Real Imports of Services',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_standard_fred.yaml',
                  'api_id': '74',
                  'col_nm': 'Percent Change from Preceding Period, '
                            'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILE: 'a656rl1q225sbea',
                  pg.OUTPUT_DIR_VAR_NM: NL_MM_OUT_DIR}),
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
                  pg.OUT_FILE: 'a822rl1q225sbea',
                  pg.OUTPUT_DIR_VAR_NM: NL_MM_OUT_DIR}),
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
                  pg.OUT_FILE: 'a823rl1q225sbea',
                  pg.OUTPUT_DIR_VAR_NM: NL_MM_OUT_DIR}),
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
                  pg.OUT_FILE: 'a824rl1q225sbea',
                  pg.OUTPUT_DIR_VAR_NM: NL_MM_OUT_DIR}),
    Page(url_path='a825rl1q225sbea.html',
         descr_nm='Real Government Consumption Expenditures and Gross '
                  'Investment: Federal: Nondefense',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '78',
                  'old_col_nm': APIs['78'][RENAME_COLS]['value'],
                  'new_col_nm': 'Percent Change from Preceding Period, '
                                'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILE: 'a825rl1q225sbea',
                  pg.OUTPUT_DIR_VAR_NM: NL_MM_OUT_DIR}),
    Page(url_path='a829rl1q225sbea.html',
         descr_nm='Real Government Consumption Expenditures and Gross '
                  'Investment: State and Local',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '79',
                  'old_col_nm': APIs['79'][RENAME_COLS]['value'],
                  'new_col_nm': 'Percent Change from Preceding Period, '
                                'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILE: 'a829rl1q225sbea',
                  pg.OUTPUT_DIR_VAR_NM: NL_MM_OUT_DIR}),
    Page(url_path='a191rp1q027sbea.html',
         descr_nm='Gross Domestic Product',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '80',
                  'old_col_nm': APIs['80'][RENAME_COLS]['value'],
                  'new_col_nm': 'Percent Change from Preceding Period, '
                                'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILE: 'a191rp1q027sbea',
                  pg.OUTPUT_DIR_VAR_NM: NL_MM_OUT_DIR}),
]
NL_RtN = 'nl_rtn'
NL_RtN_OUT_DIR = SFA_DIR / NL_RtN
NL_RtN_LIB = [
    Page(url_path='tsa.html',
         descr_nm='TSA checkpoint travel data',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={API_IDS: '50',
                  pg.OUT_FILE: 'tsa',
                  pg.OUTPUT_DIR_VAR_NM: NL_RtN_OUT_DIR,
                  api.USE_INACT_APIS_STR: 'True'}),
    Page(url_path='exhoslusm495s.html',
         descr_nm='Existing Home Sales',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'exhoslusm495s.yaml',
                  pg.OUT_FILE: 'exhoslusm495s',
                  pg.OUTPUT_DIR_VAR_NM: NL_RtN_OUT_DIR}),
    Page(url_path='totalsa.html',
         descr_nm='Vehicle Sales',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '53',
                  'old_col_nm': 'Number of Vehicle Sales (In Millions)',
                  'new_col_nm': 'Millions of Units',
                  pg.OUT_FILE: 'totalsa',
                  pg.OUTPUT_DIR_VAR_NM: NL_RtN_OUT_DIR}),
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
            pg.OUT_FILE: 'mrtssm44x72uss',
            pg.OUTPUT_DIR_VAR_NM: NL_RtN_OUT_DIR}),
    Page(url_path='vacc_doses.html',
         descr_nm='Vaccine Doses Administered',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'vacc_doses.yaml',
                  pg.OUT_FILE: 'vacc_doses',
                  pg.OUTPUT_DIR_VAR_NM: NL_RtN_OUT_DIR,
                  api.USE_INACT_APIS_STR: 'True'}),
    Page(url_path='opentable.html',
         descr_nm='Open Table seated diners data series',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'opentable.yaml',
                  'api_id': '51',
                  pg.OUT_FILE: 'opentable',
                  pg.OUTPUT_DIR_VAR_NM: NL_RtN_OUT_DIR}),
    Page(url_path='employment.html',
         descr_nm='Employment levels relative to Jan 4-31 2020',
         dir=None,
         dir_links_file=None,
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'employment.yaml',
                  'api_id': '81',
                  pg.OUT_FILE: 'employment',
                  pg.OUTPUT_DIR_VAR_NM: NL_RtN_OUT_DIR}),
]


MAIN_PAGE_DIR = [
    Page(url_path='state_level/index.html',
         descr_nm='State Level',
         dir=SL_LIB,
         dir_links_file=Path(TEMPLATES_DIR) / 'sl_links.txt',
         script=None,
         add_env=None),
    Page(url_path='nl_mm/index.html',
         descr_nm='National Level - Macro Metrics',
         dir=NL_MM_LIB,
         dir_links_file=Path(TEMPLATES_DIR) / 'nl_mm_links.txt',
         script=None,
         add_env=None),
    Page(url_path='nl_rtn/index.html',
         descr_nm='National Level - Return to Normalcy',
         dir=NL_RtN_LIB,
         dir_links_file=Path(TEMPLATES_DIR) / 'nl_rtn_links.txt',
         script=None,
         add_env=None)
]

MAIN_PAGE = Page(
    url_path='index.html',
    descr_nm=None,
    dir=MAIN_PAGE_DIR,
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
    subprocess.run([page.script.absolute(),
                    'states.csv'],
                   env=env)


if __name__ == '__main__':
    main()
