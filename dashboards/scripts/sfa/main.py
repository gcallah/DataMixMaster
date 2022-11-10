# Copyright © 2021 API MixMaster LLC. All rights reserved.
"""
Writes all pages for our SFA Dashboard.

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

STD_SCRIPT = '../standard.sh'
SFA_FRED = 'sfa_fred.yaml'
API_ID = 'api_id'
OLD_COL_NM = 'old_col_nm'
NEW_COL_NM = 'new_col_nm'

RGDP_FILE = 'a191rl1q225sbea'
RPCE_FILE = 'dpcerl1q225sbea'
RPCEG_FILE = 'dgdsrl1q225sbea'
RPCEDG_FILE = 'ddurrl1q225sbea'

RPCE = 'Real Personal Consumption Expenditures'
RGPDI = 'Real Gross Private Domestic Investment'
RGCEGI = 'Real Gov Consumption Expenditures & Gross Investment'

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
         script=Path(STD_SCRIPT),
         add_env={pg.AQL_FILE_NM: SFA_FRED,
                  API_ID: '42',
                  OLD_COL_NM: 'Net % of Domestic Banks Tightening Standards '
                              + 'for Commercial and Industrial Loans to '
                              + 'Large and Middle-Market Firms',
                  NEW_COL_NM: 'Percent',
                  pg.OUT_FILES:
                  f'{PTML_DIR}/drtscilm.ptml,'
                  f'{OUT_DIR}/drtscilm.csv'}),
    Page(descr_nm='Senior Loan Officer Opinion Survey - Commercial Loans '
                  '- Small Firms',
         script=Path(STD_SCRIPT),
         add_env={pg.AQL_FILE_NM: SFA_FRED,
                  OLD_COL_NM: 'Net % of Domestic Banks Tightening Standards '
                              + 'for Commercial and Industrial Loans to '
                              + 'Small Firms',
                  NEW_COL_NM: 'Percent',
                  API_ID: '43',
                  pg.OUT_FILES:
                  f'{PTML_DIR}/drtscis.ptml,'
                  f'{OUT_DIR}/drtscis.csv'}),
    Page(descr_nm='Senior Loan Officer Opinion Survey - Consumer Loans',
         script=Path(STD_SCRIPT),
         add_env={pg.AQL_FILE_NM: SFA_FRED,
                  OLD_COL_NM: 'Senior Loan Officer Survey: Net % of Domestic '
                              + 'Banks Tightening Standards on Consumer '
                              + 'Loans, Credit Cards',
                  NEW_COL_NM: 'Percent',
                  API_ID: '33',
                  pg.OUT_FILES:
                  f'{PTML_DIR}/drtsclcc.ptml,'
                  f'{OUT_DIR}/drtsclcc.csv'}),
    Page(descr_nm='Unemployment Rate',
         script=Path(STD_SCRIPT),
         add_env={pg.AQL_FILE_NM: SFA_FRED,
                  OLD_COL_NM: 'US: Unemployment Rate',
                  NEW_COL_NM: 'Percent',
                  API_ID: 'UNRATE',
                  pg.OUT_FILES:
                  f'{PTML_DIR}/unrate.ptml,'
                  f'{OUT_DIR}/unrate.csv'}),
    Page(descr_nm='Total Unemployment Rate',
         script=Path(STD_SCRIPT),
         add_env={pg.AQL_FILE_NM: SFA_FRED,
                  OLD_COL_NM: 'US: Total Unemployed Plus Marginally Employed',
                  NEW_COL_NM: 'Percent',
                  API_ID: '44',
                  pg.OUT_FILES:
                  f'{PTML_DIR}/u6rate.ptml,'
                  f'{OUT_DIR}/u6rate.csv'}),
    Page(descr_nm='Housing Starts',
         script=Path(STD_SCRIPT),
         add_env={pg.AQL_FILE_NM: SFA_FRED,
                  API_ID: '47',
                  OLD_COL_NM: 'Housing Starts: Total: New Privately Owned '
                              + 'Housing Units Started',
                  NEW_COL_NM: 'Thousands of Units',
                  pg.OUT_FILES: f'{PTML_DIR}/houst.ptml,'
                  f'{OUT_DIR}/houst.csv'}),
    Page(descr_nm='US Producer Price Index',
         script=Path(STD_SCRIPT),
         add_env={pg.AQL_FILE_NM: SFA_FRED,
                  API_ID: '48',
                  OLD_COL_NM: 'Producer Price Index by Commodity: '
                              + 'All Commodities',
                  NEW_COL_NM: 'Index 1982=100',
                  pg.OUT_FILES:
                  f'{PTML_DIR}/ppiaco.ptml,'
                  f'{OUT_DIR}/ppiaco.csv'}),
    Page(descr_nm='US Industrial Production Index',
         script=Path(STD_SCRIPT),
         add_env={pg.AQL_FILE_NM: SFA_FRED,
                  API_ID: '49',
                  OLD_COL_NM: 'Industrial Production: Total Index',
                  NEW_COL_NM: 'Index 2012=100',
                  pg.OUT_FILES:
                  f'{PTML_DIR}/indpro.ptml,'
                  f'{OUT_DIR}/indpro.csv'}),
    Page(descr_nm='Real Gross Domestic Product',
         script=Path(STD_SCRIPT),
         add_env={pg.AQL_FILE_NM: SFA_FRED,
                  API_ID: '56',
                  OLD_COL_NM: 'Real Gross Domestic Product',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES:
                  f'{PTML_DIR}/{RGDP_FILE}.ptml,'
                  f'{OUT_DIR}/{RGDP_FILE}.csv'}),
    Page(descr_nm=f'{RPCE}',
         script=Path(STD_SCRIPT),
         add_env={pg.AQL_FILE_NM: SFA_FRED,
                  API_ID: '57',
                  OLD_COL_NM: f'{RPCE}',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES:
                  f'{PTML_DIR}/RPCE_FILE.ptml,'
                  f'{OUT_DIR}/RPCE_FILE.csv'}),
    Page(descr_nm=f'{RPCE}: Goods',
         script=Path(STD_SCRIPT),
         add_env={pg.AQL_FILE_NM: SFA_FRED,
                  API_ID: '58',
                  OLD_COL_NM: f'{RPCE}: Goods',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES:
                  f'{PTML_DIR}/RPCEG_FILE.ptml,'
                  f'{OUT_DIR}/RPCEG_FILE.csv'}),
    Page(descr_nm=f'{RPCE}: Durable Goods',
         script=Path(STD_SCRIPT),
         add_env={pg.AQL_FILE_NM: SFA_FRED,
                  API_ID: '59',
                  OLD_COL_NM: f'{RPCE}: Goods: Durable Goods',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES:
                  f'{PTML_DIR}/RPCEDG_FILE.ptml,'
                  f'{OUT_DIR}/RPCEDG_FILE.csv'}),
    Page(descr_nm=f'{RPCE}: Non-Durable Goods',
         script=Path(STD_SCRIPT),
         add_env={pg.AQL_FILE_NM: SFA_FRED,
                  API_ID: '60',
                  OLD_COL_NM: f'{RPCE}: Goods: Nondurable Goods',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/dndgrl1q225sbea.ptml,'
                  f'{OUT_DIR}/dndgrl1q225sbea.csv'}),
    Page(descr_nm=f'{RPCE}: Services',
         script=Path(STD_SCRIPT),
         add_env={pg.AQL_FILE_NM: SFA_FRED,
                  API_ID: '61',
                  OLD_COL_NM: f'{RPCE}: Services',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/dserrl1q225sbea.ptml,'
                  f'{OUT_DIR}/dserrl1q225sbea.csv'}),
    Page(descr_nm='{RGPDI}',
         script=Path(STD_SCRIPT),
         add_env={pg.AQL_FILE_NM: SFA_FRED,
                  API_ID: '62',
                  OLD_COL_NM: f'{RGPDI}',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a006rl1q225sbea.ptml,'
                  f'{OUT_DIR}/a006rl1q225sbea.csv'}),
    Page(descr_nm='{RGPDI}: Fixed Investment',
         script=Path(STD_SCRIPT),
         add_env={pg.AQL_FILE_NM: SFA_FRED,
                  API_ID: '63',
                  OLD_COL_NM: f'{RGPDI}: Fixed Investment',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a007rl1q225sbea.ptml,'
                  f'{OUT_DIR}/a007rl1q225sbea.csv'}),
    Page(descr_nm='{RGPDI}: Fixed Investment: '
                  'Nonresidential',
         script=Path(STD_SCRIPT),
         add_env={pg.AQL_FILE_NM: SFA_FRED,
                  API_ID: '64',
                  OLD_COL_NM: f'{RGPDI}: Fixed Investment: Nonresidential',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a008rl1q225sbea.ptml,'
                  f'{OUT_DIR}/a008rl1q225sbea.csv'}),
    Page(descr_nm='{RGPDI}: Fixed Investment: '
                  'Nonresidential: Structures',
         script=Path(STD_SCRIPT),
         add_env={pg.AQL_FILE_NM: SFA_FRED,
                  API_ID: '65',
                  OLD_COL_NM: f'{RGPDI}: Fixed Investment: '
                  + 'Nonresidential: Structures',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a009rl1q225sbea.ptml,'
                  f'{OUT_DIR}/a009rl1q225sbea.csv'}),
    Page(descr_nm='{RGPDI}: Fixed Investment: '
                  'Nonresidential: Equipment',
         script=Path(STD_SCRIPT),
         add_env={pg.AQL_FILE_NM: SFA_FRED,
                  API_ID: '66',
                  OLD_COL_NM: f'{RGPDI}: Fixed Investment: '
                  + 'Nonresidential: Equipment',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/y033rl1q225sbea.ptml,'
                  f'{OUT_DIR}/y033rl1q225sbea.csv'}),
    Page(descr_nm='{RGPDI}: Fixed Investment: '
                  'Nonresidential: Intellectual Property Products',
         script=Path(STD_SCRIPT),
         add_env={pg.AQL_FILE_NM: SFA_FRED,
                  API_ID: '67',
                  OLD_COL_NM: f'{RGPDI}: Fixed Investment: '
                  + 'Nonresidential: Intellectual Property Products',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/y001rl1q225sbea.ptml,'
                  f'{OUT_DIR}/y001rl1q225sbea.csv'}),
    Page(descr_nm='{RGPDI}: Fixed Investment: Residential',
         script=Path(STD_SCRIPT),
         add_env={pg.AQL_FILE_NM: SFA_FRED,
                  API_ID: '68',
                  OLD_COL_NM: f'{RGPDI}: Fixed Investment: Residential',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a011rl1q225sbea.ptml,'
                  f'{OUT_DIR}/a011rl1q225sbea.csv'}),
    Page(descr_nm='Real Exports of Goods and Services',
         script=Path(STD_SCRIPT),
         add_env={pg.AQL_FILE_NM: SFA_FRED,
                  API_ID: '69',
                  OLD_COL_NM: 'Real Exports of Goods and Services',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a020rl1q158sbea.ptml,'
                  f'{OUT_DIR}/a020rl1q158sbea.csv'}),
    Page(descr_nm='Real Exports of Goods',
         script=Path(STD_SCRIPT),
         add_env={pg.AQL_FILE_NM: SFA_FRED,
                  API_ID: '70',
                  OLD_COL_NM: 'Real Exports of Goods',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a253rl1q225sbea.ptml,'
                  f'{OUT_DIR}/a253rl1q225sbea.csv'}),
    Page(descr_nm='Real Exports of Services',
         script=Path(STD_SCRIPT),
         add_env={pg.AQL_FILE_NM: SFA_FRED,
                  API_ID: '71',
                  OLD_COL_NM: 'Real Exports of Services',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a646rl1q225sbea.ptml,'
                  f'{OUT_DIR}/a646rl1q225sbea.csv'}),
    Page(descr_nm='Real Imports of Goods and Services',
         script=Path(STD_SCRIPT),
         add_env={pg.AQL_FILE_NM: SFA_FRED,
                  API_ID: '72',
                  OLD_COL_NM: 'Real Imports of Goods and Services',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a021rl1q158sbea.ptml,'
                  f'{OUT_DIR}/a021rl1q158sbea.csv'}),
    Page(descr_nm='Real Imports of Goods',
         script=Path(STD_SCRIPT),
         add_env={pg.AQL_FILE_NM: SFA_FRED,
                  API_ID: '73',
                  OLD_COL_NM: 'Real Imports of Goods',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a255rl1q225sbea.ptml,'
                  f'{OUT_DIR}/a255rl1q225sbea.csv'}),
    Page(descr_nm='Real Imports of Services',
         script=Path(STD_SCRIPT),
         add_env={pg.AQL_FILE_NM: SFA_FRED,
                  API_ID: '74',
                  OLD_COL_NM: 'Real Imports of Services',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a656rl1q225sbea.ptml,'
                  f'{OUT_DIR}/a656rl1q225sbea.csv'}),
    Page(descr_nm='Real Government Consumption Expenditures and Gross '
                  'Investment',
         script=Path(STD_SCRIPT),
         add_env={pg.AQL_FILE_NM: SFA_FRED,
                  API_ID: '75',
                  OLD_COL_NM: f'{RGCEGI} (% Change)',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a822rl1q225sbea.ptml,'
                  f'{OUT_DIR}/a822rl1q225sbea.csv'}),
    Page(descr_nm='Real Government Consumption Expenditures and Gross '
                  'Investment: Federal',
         script=Path(STD_SCRIPT),
         add_env={pg.AQL_FILE_NM: SFA_FRED,
                  API_ID: '76',
                  OLD_COL_NM: f'{RGCEGI}: Federal (% Change)',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a823rl1q225sbea.ptml,'
                  f'{OUT_DIR}/a823rl1q225sbea.csv'}),
    Page(descr_nm='Real Government Consumption Expenditures and Gross '
                  'Investment: Federal: National Defense',
         script=Path(STD_SCRIPT),
         add_env={pg.AQL_FILE_NM: SFA_FRED,
                  API_ID: '77',
                  OLD_COL_NM: f'{RGCEGI}: Federal: '
                  + 'National Defense (% Change)',
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a824rl1q225sbea.ptml,'
                  f'{OUT_DIR}/a824rl1q225sbea.csv'}),
    Page(descr_nm='Real Government Consumption Expenditures and Gross '
                  'Investment: Federal: Nondefense',
         script=Path(STD_SCRIPT),
         add_env={pg.AQL_FILE_NM: SFA_FRED,
                  API_ID: 'A825RL1Q225SBEA',
                  OLD_COL_NM:
                  APIs['A825RL1Q225SBEA'][ds.COLS]['value'][ds.API_RENAME],
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a825rl1q225sbea.ptml,'
                  f'{OUT_DIR}/a825rl1q225sbea.csv'}),
    Page(descr_nm='Real Government Consumption Expenditures and Gross '
                  'Investment: State and Local',
         script=Path(STD_SCRIPT),
         add_env={pg.AQL_FILE_NM: SFA_FRED,
                  API_ID: 'A829RL1Q225SBEA',
                  OLD_COL_NM:
                  APIs['A829RL1Q225SBEA'][ds.COLS]['value'][ds.API_RENAME],
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a829rl1q225sbea.ptml,'
                                f'{OUT_DIR}/a829rl1q225sbea.csv'}),
    Page(descr_nm='Gross Domestic Product',
         script=Path(STD_SCRIPT),
         add_env={pg.AQL_FILE_NM: SFA_FRED,
                  API_ID: 'A191RP1Q027SBEA',
                  OLD_COL_NM:
                  APIs['A191RP1Q027SBEA'][ds.COLS]['value'][ds.API_RENAME],
                  NEW_COL_NM: 'Percent Change from Preceding Period, '
                              'Seasonally Adjusted Annual Rate',
                  pg.OUT_FILES: f'{PTML_DIR}/a191rp1q027sbea.ptml,'
                  f'{OUT_DIR}/a191rp1q027sbea.csv'}),
# It appears the TSA site is blocking our read of their page.  # noqa E122
#    Page(descr_nm='TSA checkpoint travel data',  # noqa E122
#         script=Path(STD_SCRIPT),  # noqa E122
#         add_env={'api_ids': '50',  # noqa E122
#                  pg.OUT_FILES: f'{PTML_DIR}/tsa.ptml,{OUT_DIR}/tsa.csv'}),  # noqa E122
    Page(descr_nm='Existing Home Sales',
         script=Path(STD_SCRIPT),
         add_env={pg.AQL_FILE_NM: 'exhoslusm495s.yaml',
                  pg.OUT_FILES: f'{PTML_DIR}/exhoslusm495s.ptml,'
                  + '{OUT_DIR}/exhoslusm495s.csv'}),
    Page(descr_nm='Vehicle Sales',
         script=Path(STD_SCRIPT),
         add_env={pg.AQL_FILE_NM: SFA_FRED,
                  API_ID: '53',
                  OLD_COL_NM: 'Number of Vehicle Sales (In Millions)',
                  NEW_COL_NM: 'Millions of Units',
                  pg.OUT_FILES: f'{PTML_DIR}/totalsa.ptml,'
                  + '{OUT_DIR}/totalsa.csv'}),
    Page(descr_nm='Retail and Food Sales',
         script=Path(STD_SCRIPT),
         add_env={
             pg.AQL_FILE_NM: SFA_FRED,
             API_ID: '54',
             OLD_COL_NM: 'Retail Trade and Food Services Sales (In Millions)',
             NEW_COL_NM: 'Millions of Dollars',
             pg.OUT_FILES: f'{PTML_DIR}/mrtssm44x72uss.ptml,'
             + '{OUT_DIR}/mrtssm44x72uss.csv'}),
# The data source either moved or removed their data for this.  # noqa E122
#    Page(descr_nm='Vaccine Doses Administered',  # noqa E122
#         script=Path(STD_SCRIPT),  # noqa E122
#         add_env={pg.AQL_FILE_NM: 'vacc_doses.yaml',  # noqa E122
#                  pg.OUT_FILES: f'{PTML_DIR}/vacc_doses.ptml,'  # noqa E122
#                                f'{OUT_DIR}/vacc_doses.csv'}),  # noqa E122
# TODO: Figure out why this is broken.  # noqa E122
#    Page(descr_nm='Open Table seated diners data series',  # noqa E122
#         script=Path(STD_SCRIPT),  # noqa E122
#         add_env={pg.AQL_FILE_NM: 'opentable.yaml',  # noqa E122
#                  API_ID: '51',  # noqa E122
#                  pg.OUT_FILES: f'{PTML_DIR}/opentable.ptml,'  # noqa E122
#                                f'{OUT_DIR}/opentable.csv'}),  # noqa E122
# TODO: Fix  # noqa E122
#    Page(descr_nm='Employment levels relative to Jan 4-31 2020',  # noqa E122
#         script=Path(STD_SCRIPT),  # noqa E122
#         add_env={pg.AQL_FILE_NM: 'employment.yaml',  # noqa E122
#                  pg.OUT_FILES: f'{PTML_DIR}/employment.ptml,'  # noqa E122
#                                f'{OUT_DIR}/employment.csv'}),  # noqa E122
#    Page(descr_nm='Net % of Domestic Banks Tightening '  # noqa E122
#                  + 'Standards for Qualified '  # noqa E122
#                  + 'Mortgage Non-Jumbo, Non-GSE-Eligible Mortgage Loans',  # noqa E122
#         script=Path(STD_SCRIPT),  # noqa E122
#         add_env={pg.AQL_FILE_NM: SFA_FRED,  # noqa E122
#                  API_ID: '217',  # noqa E122
#                  OLD_COL_NM: 'Net % of Domestic Banks Tightening Standards '  # noqa E122
#                              + 'for Qualified Mortgage Non-Jumbo, '  # noqa E122
#                              + 'Non-GSE-Eligible Mortgage Loans [FRED]',  # noqa E122
#                  NEW_COL_NM: 'Net % of Domestic Banks',  # noqa E122
#                  pg.OUT_FILES: f'{PTML_DIR}/sublpdhmsqnq.ptml,'  # noqa E122
#                                f'{OUT_DIR}/sublpdhmsqnq.csv'}),  # noqa E122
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
    subprocess.run([page.script.absolute()], env=env)


def _env_add_includes(env) -> dict:
    env[rpt.INCLS] = json.dumps({
        rpt.HEAD_INCLS: ['head.txt'],
        rpt.PRE_TBL_INCLS: ['sidebar.txt'],
    })
    return env


if __name__ == '__main__':
    main()
