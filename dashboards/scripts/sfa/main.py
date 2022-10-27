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

import data.apis as apis
import report.rpt as rpt
import report.data_set as ds
import dashboards.scripts.page_gen as pg

OUT_DIR = Path(os.getenv("OUT_DIR"))
PTML_DIR = os.getenv(
    "PTML_DIR", default=f"{OUT_DIR.absolute()}/html_src"
)
TEMPLATES_DIR = os.getenv(
    "TEMPLATES_DIR", default=f"{OUT_DIR.absolute()}/templates"
)
Page = namedtuple('Page', ['descr_nm',
                           'script',
                           'add_env'])
APIs = apis.fetch_APIs_as_dict(active_only=False)

OLD_COL_NM = 'old_col_nm'
NEW_COL_NM = 'new_col_nm'

LIB = [
# TODO: "connection reset by peer" responses cause the covid
# reports to fail. We should investigate and fix.
     Page(descr_nm='Covid Unemployment Data by State',
          script=Path('covid_unemp.sh'),
          add_env={}),
# TODO: Remove HMDA
#     Page(descr_nm='HMDA by State, Sex, and Race',
#          script=Path('hmda.sh'),
#          add_env={}),
    Page(descr_nm='Senior Loan Officer Opinion Survey - Commercial Loans '
                  '- Large and Middle-Market Firms',
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '42',
                  OLD_COL_NM: 'Net % of Domestic Banks Tightening Standards for Commercial and Industrial Loans to Large and Middle-Market Firms',
                  NEW_COL_NM: 'Percent',
                  pg.OUT_FILES: f'{PTML_DIR}/drtscilm.ptml,{OUT_DIR}/drtscilm.csv'}),
    Page(descr_nm='Senior Loan Officer Opinion Survey - Commercial Loans '
                  '- Small Firms',
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  OLD_COL_NM: 'Net % of Domestic Banks Tightening Standards for Commercial and Industrial Loans to Small Firms',
                  NEW_COL_NM: 'Percent',
                  'api_id': '43',
                  pg.OUT_FILES: f'{PTML_DIR}/drtscis.ptml,{OUT_DIR}/drtscis.csv'}),
    Page(descr_nm='Senior Loan Officer Opinion Survey - Consumer Loans',
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  OLD_COL_NM: 'Senior Loan Officer Survey: Net % of Domestic Banks Tightening Standards on Consumer Loans, Credit Cards',
                  NEW_COL_NM: 'Percent',
                  'api_id': '33',
                  pg.OUT_FILES: f'{PTML_DIR}/drtsclcc.ptml,{OUT_DIR}/drtsclcc.csv'}),
    Page(descr_nm='Unemployment Rate',
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  OLD_COL_NM: 'US: Unemployment Rate',
                  NEW_COL_NM: 'Percent',
                  'api_id': 'UNRATE',
                  pg.OUT_FILES: f'{PTML_DIR}/unrate.ptml,{OUT_DIR}/unrate.csv'}),
    Page(descr_nm='Total Unemployment Rate',
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  OLD_COL_NM: 'US: Total Unemployed Plus Marginally Employed',
                  NEW_COL_NM: 'Percent',
                  'api_id': '44',
                  pg.OUT_FILES: f'{PTML_DIR}/u6rate.ptml,{OUT_DIR}/u6rate.csv'}),
# Not updating this page for the time-being. FRED gives us a 503 response, but
# I don't see why and I don't see a fix.
#    Page(descr_nm='Initial Jobless Claims 4 week moving average',
#         script=Path('../standard.sh'),
#         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
#                  'api_id': '22',
#                  OLD_COL_NM: '4-Week Moving Avg. of Init. Jobless Claims',
#                  NEW_COL_NM: 'Percent',
#                  pg.OUT_FILES: f'{PTML_DIR}/ic4wsa.ptml,{OUT_DIR}/ic4wsa.csv'}),
# Not updating this page for the time-being. FRED gives us a 503 response, but
# I don't see why and I don't see a fix.
#    Page(descr_nm='Commercial Loans Held at Banks',
#         script=Path('../standard.sh'),
#         add_env={
#             pg.AQL_FILE_NM: 'sfa_fred.yaml',
#             'api_id': '46',
#             OLD_COL_NM: 'Commercial and Industrial Loans (Billions of USD)',
#             NEW_COL_NM: 'Billions of U.S. Dollars',
#             pg.OUT_FILES: f'{PTML_DIR}/totci.ptml,{OUT_DIR}/totci.csv'}),
    Page(descr_nm='Housing Starts',
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '47',
                  'old_col_nm': 'Housing Starts: Total: New Privately Owned Housing Units Started',
                  'new_col_nm': 'Thousands of Units',
                  pg.OUT_FILES: f'{PTML_DIR}/houst.ptml,{OUT_DIR}/houst.csv'}),
    Page(descr_nm='US Producer Price Index',
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '48',
                  OLD_COL_NM: 'Producer Price Index by Commodity: All Commodities',
                  NEW_COL_NM: 'Index 1982=100',
                  pg.OUT_FILES: f'{PTML_DIR}/ppiaco.ptml,{OUT_DIR}/ppiaco.csv'}),
    Page(descr_nm='US Industrial Production Index',
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '49',
                  OLD_COL_NM: 'Industrial Production: Total Index',
                  NEW_COL_NM: 'Index 2012=100',
                  pg.OUT_FILES: f'{PTML_DIR}/indpro.ptml,{OUT_DIR}/indpro.csv'}),
    Page(descr_nm='Real Gross Domestic Product',
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '56',
                  OLD_COL_NM: 'Real Gross Domestic Product',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a191rl1q225sbea.ptml,{OUT_DIR}/a191rl1q225sbea.csv'}),
    Page(descr_nm='Real Personal Consumption Expenditures',
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '57',
                  OLD_COL_NM: 'Real Personal Consumption Expenditures',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/dpcerl1q225sbea.ptml,{OUT_DIR}/dpcerl1q225sbea.csv'}),
    Page(descr_nm='Real Personal Consumption Expenditures: Goods',
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '58',
                  OLD_COL_NM: 'Real Personal Consumption Expenditures: Goods',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/dgdsrl1q225sbea.ptml,{OUT_DIR}/dgdsrl1q225sbea.csv'}),
    Page(descr_nm='Real Personal Consumption Expenditures: Durable Goods',
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '59',
                  OLD_COL_NM: 'Real Personal Consumption Expenditures: Goods: Durable Goods',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/ddurrl1q225sbea.ptml,{OUT_DIR}/ddurrl1q225sbea.csv'}),
    Page(descr_nm='Real Personal Consumption Expenditures: Non-Durable Goods',
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '60',
                  OLD_COL_NM: 'Real Personal Consumption Expenditures: Goods: Nondurable Goods',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/dndgrl1q225sbea.ptml,{OUT_DIR}/dndgrl1q225sbea.csv'}),
    Page(descr_nm='Real Personal Consumption Expenditures: Services',
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '61',
                  OLD_COL_NM: 'Real Personal Consumption Expenditures: Services',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/dserrl1q225sbea.ptml,{OUT_DIR}/dserrl1q225sbea.csv'}),
    Page(descr_nm='Real Gross Private Domestic Investment',
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '62',
                  OLD_COL_NM: 'Real Gross Private Domestic Investment',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a006rl1q225sbea.ptml,{OUT_DIR}/a006rl1q225sbea.csv'}),
    Page(descr_nm='Real Gross Private Domestic Investment: Fixed Investment',
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '63',
                  OLD_COL_NM: 'Real Gross Private Domestic Investment: Fixed Investment',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a007rl1q225sbea.ptml,{OUT_DIR}/a007rl1q225sbea.csv'}),
    Page(descr_nm='Real Gross Private Domestic Investment: Fixed Investment: '
                  'Nonresidential',
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '64',
                  OLD_COL_NM: 'Real Gross Private Domestic Investment: Fixed Investment: Nonresidential',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a008rl1q225sbea.ptml,{OUT_DIR}/a008rl1q225sbea.csv'}),
    Page(descr_nm='Real Gross Private Domestic Investment: Fixed Investment: '
                  'Nonresidential: Structures',
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '65',
                  OLD_COL_NM: 'Real Gross Private Domestic Investment: Fixed Investment: Nonresidential: Structures',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a009rl1q225sbea.ptml,{OUT_DIR}/a009rl1q225sbea.csv'}),
    Page(descr_nm='Real Gross Private Domestic Investment: Fixed Investment: '
                  'Nonresidential: Equipment',
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '66',
                  OLD_COL_NM: 'Real Gross Private Domestic Investment: Fixed Investment: Nonresidential: Equipment',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/y033rl1q225sbea.ptml,{OUT_DIR}/y033rl1q225sbea.csv'}),
    Page(descr_nm='Real Gross Private Domestic Investment: Fixed Investment: '
                  'Nonresidential: Intellectual Property Products',
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '67',
                  OLD_COL_NM: 'Real Gross Private Domestic Investment: Fixed Investment: Nonresidential: Intellectual Property Products',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/y001rl1q225sbea.ptml,{OUT_DIR}/y001rl1q225sbea.csv'}),
    Page(descr_nm='Real Gross Private Domestic Investment: Fixed Investment: Residential',
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '68',
                  OLD_COL_NM: 'Real Gross Private Domestic Investment: Fixed Investment: Residential',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a011rl1q225sbea.ptml,{OUT_DIR}/a011rl1q225sbea.csv'}),
    Page(descr_nm='Real Exports of Goods and Services',
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '69',
                  OLD_COL_NM: 'Real Exports of Goods and Services',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a020rl1q158sbea.ptml,{OUT_DIR}/a020rl1q158sbea.csv'}),
    Page(descr_nm='Real Exports of Goods',
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '70',
                  OLD_COL_NM: 'Real Exports of Goods',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a253rl1q225sbea.ptml,{OUT_DIR}/a253rl1q225sbea.csv'}),
    Page(descr_nm='Real Exports of Services',
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '71',
                  OLD_COL_NM: 'Real Exports of Services',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a646rl1q225sbea.ptml,{OUT_DIR}/a646rl1q225sbea.csv'}),
    Page(descr_nm='Real Imports of Goods and Services',
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '72',
                  OLD_COL_NM: 'Real Imports of Goods and Services',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a021rl1q158sbea.ptml,{OUT_DIR}/a021rl1q158sbea.csv'}),
    Page(descr_nm='Real Imports of Goods',
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '73',
                  OLD_COL_NM: 'Real Imports of Goods',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a255rl1q225sbea.ptml,{OUT_DIR}/a255rl1q225sbea.csv'}),
    Page(descr_nm='Real Imports of Services',
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '74',
                  OLD_COL_NM: 'Real Imports of Services',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a656rl1q225sbea.ptml,{OUT_DIR}/a656rl1q225sbea.csv'}),
    Page(descr_nm='Real Government Consumption Expenditures and Gross '
                  'Investment',
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '75',
                  OLD_COL_NM: 'Real Gov Consumption Expenditures & Gross Investment (% Change)',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a822rl1q225sbea.ptml,{OUT_DIR}/a822rl1q225sbea.csv'}),
    Page(descr_nm='Real Government Consumption Expenditures and Gross '
                  'Investment: Federal',
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '76',
                  OLD_COL_NM: 'Real Gov Consumption Expenditures & Gross Investment: Federal (% Change)',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a823rl1q225sbea.ptml,{OUT_DIR}/a823rl1q225sbea.csv'}),
    Page(descr_nm='Real Government Consumption Expenditures and Gross '
                  'Investment: Federal: National Defense',
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '77',
                  OLD_COL_NM: 'Real Gov Consumption Expenditures & Gross Investment: Federal: National Defense (% Change)',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a824rl1q225sbea.ptml,{OUT_DIR}/a824rl1q225sbea.csv'}),
    Page(descr_nm='Real Government Consumption Expenditures and Gross '
                  'Investment: Federal: Nondefense',
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': 'A825RL1Q225SBEA',
                  'old_col_nm': APIs['A825RL1Q225SBEA'][ds.COLS]['value'][ds.API_RENAME],
                  'new_col_nm': 'Percent Change from Preceding Period, '
                                'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a825rl1q225sbea.ptml,{OUT_DIR}/a825rl1q225sbea.csv'}),
    Page(descr_nm='Real Government Consumption Expenditures and Gross '
                  'Investment: State and Local',
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': 'A829RL1Q225SBEA',
                  'old_col_nm': APIs['A829RL1Q225SBEA'][ds.COLS]['value'][ds.API_RENAME],
                  'new_col_nm': 'Percent Change from Preceding Period, '
                                'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a829rl1q225sbea.ptml,{OUT_DIR}/a829rl1q225sbea.csv'}),
    Page(descr_nm='Gross Domestic Product',
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': 'A191RP1Q027SBEA',
                  'old_col_nm': APIs['A191RP1Q027SBEA'][ds.COLS]['value'][ds.API_RENAME],
                  'new_col_nm': 'Percent Change from Preceding Period, '
                                'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a191rp1q027sbea.ptml,{OUT_DIR}/a191rp1q027sbea.csv'}),
# It appears the TSA site is blocking our read of their page.
#    Page(descr_nm='TSA checkpoint travel data',
#         script=Path('../standard.sh'),
#         add_env={'api_ids': '50',
#                  pg.OUT_FILES: f'{PTML_DIR}/tsa.ptml,{OUT_DIR}/tsa.csv'}),
    Page(descr_nm='Existing Home Sales',
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'exhoslusm495s.yaml',
                  pg.OUT_FILES: f'{PTML_DIR}/exhoslusm495s.ptml,{OUT_DIR}/exhoslusm495s.csv'}),
    Page(descr_nm='Vehicle Sales',
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '53',
                  'old_col_nm': 'Number of Vehicle Sales (In Millions)',
                  'new_col_nm': 'Millions of Units',
                  pg.OUT_FILES: f'{PTML_DIR}/totalsa.ptml,{OUT_DIR}/totalsa.csv'}),
    Page(descr_nm='Retail and Food Sales',
         script=Path('../standard.sh'),
         add_env={
             pg.AQL_FILE_NM: 'sfa_fred.yaml',
             'api_id': '54',
             'old_col_nm': 'Retail Trade and Food Services Sales (In Millions)',
             'new_col_nm': 'Millions of Dollars',
             pg.OUT_FILES: f'{PTML_DIR}/mrtssm44x72uss.ptml,{OUT_DIR}/mrtssm44x72uss.csv'}),
# The data source either moved or removed their data for this.
#    Page(descr_nm='Vaccine Doses Administered',
#         script=Path('../standard.sh'),
#         add_env={pg.AQL_FILE_NM: 'vacc_doses.yaml',
#                  pg.OUT_FILES: f'{PTML_DIR}/vacc_doses.ptml,{OUT_DIR}/vacc_doses.csv'}),
# TODO: Figure out why this is broken.
#    Page(descr_nm='Open Table seated diners data series',
#         script=Path('../standard.sh'),
#         add_env={pg.AQL_FILE_NM: 'opentable.yaml',
#                  'api_id': '51',
#                  pg.OUT_FILES: f'{PTML_DIR}/opentable.ptml,{OUT_DIR}/opentable.csv'}),
# TODO: Fix
#    Page(descr_nm='Employment levels relative to Jan 4-31 2020',
#         script=Path('../standard.sh'),
#         add_env={pg.AQL_FILE_NM: 'employment.yaml',
#                  pg.OUT_FILES: f'{PTML_DIR}/employment.ptml,{OUT_DIR}/employment.csv'}),
    Page(descr_nm='Net % of Domestic Banks Tightening Standards for Qualified Mortgage Non-Jumbo, Non-GSE-Eligible Mortgage Loans',
         script=Path('../standard.sh'),
         add_env={pg.AQL_FILE_NM: 'sfa_fred.yaml',
                  'api_id': '217',
                  'old_col_nm': 'Net % of Domestic Banks Tightening Standards for Qualified Mortgage Non-Jumbo, Non-GSE-Eligible Mortgage Loans [FRED]',
                  'new_col_nm': 'Net % of Domestic Banks',
                  pg.OUT_FILES: f'{PTML_DIR}/sublpdhmsqnq.ptml,{OUT_DIR}/sublpdhmsqnq.csv'}),
]


def main():
    """
    Fetches data for and writes all sfa pages.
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
    env[rpt.INCLS] = json.dumps({
        rpt.HEAD_INCLS: ['head.txt'],
        rpt.PRE_TBL_INCLS: ['sidebar.txt'],
    })
    return env


if __name__ == '__main__':
    main()
