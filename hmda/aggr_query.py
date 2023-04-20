import data.db_connect as dbc

import hmda.aggr_query_form as aqf
import hmda.fields as flds

HMDA_DB = dbc.HMDA_DB
REGIONS = 'regions'

TEST_FLDS = [flds.ACTION, flds.PURCH_TYPE]

TEST_AGGRS = [
    {
        aqf.FIELDS: [flds.ACTION, flds.PURCH_TYPE],
        REGIONS: {
            'TX':
            [
                {
                    1: 473,
                    2: 568,
                    3: 231,
                    4: 999,
                },
                {
                    0: 45,
                    1: 57,
                    2: 32,
                    3: 566,
                },
            ],
            'US':
            [
                {
                    1: 2473,
                    2: 4568,
                    3: 2231,
                    4: 3999,
                },
                {
                    0: 745,
                    1: 757,
                    2: 832,
                    3: 9566,
                },
            ]
        },

    },
]


def fetch_aggrs(flds: list, nation: bool = True, states: list = None) -> list:
    """
    More geo specs coming!
    """
    return TEST_AGGRS
