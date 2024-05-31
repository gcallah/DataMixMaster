import backendcore.data.form_filler as ff

import geo_data.country_query as cqry

import datasource.data_source as dsrc

from common.api_consts import (
    CITE,
    CREATOR,
)

# We need a common fields module for this and fred source.
ANALYZER = 'series_analyzer'
FRED = 'FRED'
SERIES_ID = 'series_id'
SERIES_ID_LEN = 20

FRED_FORM = (dsrc.DSRC_COMMON_FLDS
             +
             [
                 {
                     ff.FLD_NM: CREATOR,
                     ff.DEFAULT: FRED,
                 },
                 {
                     ff.FLD_NM: SERIES_ID,
                     ff.FLD_LEN: SERIES_ID_LEN,
                     ff.QSTN: 'What is the series ID',
                 },
                 {
                     ff.FLD_NM: CITE,
                     ff.FLD_LEN: dsrc.DESCR_LEN,
                     ff.QSTN: 'How should we cite this API',
                     ff.DEFAULT: 'St. Louis Federal Reserve Economic Data'
                 },
                 {
                     ff.FLD_NM: dsrc.COUNTRY,
                     ff.QSTN: 'Do you want to add a country (opt.)',
                     ff.CHOICES: cqry.get_choices(),
                     ff.OPT: True,
                     ff.DEFAULT: ''
                 },
                 {
                     ff.FLD_NM: ANALYZER,
                     ff.QSTN: 'Do you want to add a series analyzer (opt.)',
                     ff.OPT: True,
                     ff.DEFAULT: ''
                 },
             ])


def get_form_flds():
    return FRED_FORM
