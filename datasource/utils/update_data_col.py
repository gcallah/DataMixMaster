import data.db_connect as dbc
from api_data.api_query import (API_COLLECT)
from common.api_consts import (
    API_ID, COLS, DATA_COL, LEGACY, DATA_COL_LEGACY, ACTIVE,
)

from icecream import ic


def main():
    dbc.connectDB()
    apis = dbc.select_cursor(db_nm=dbc.API_DB,
                             collect_nm=API_COLLECT,
                             filters={COLS: {'$exists': True},
                                      ACTIVE: True,
                                      API_ID:'LNDGLDPMEURO'},
                             limit=1)
    count_api = 0
    count_col = 0
    for api in apis:
        count_api += 1
        cols = api[COLS]
        api_has_col = False
        api_id = api[API_ID]
        prev_col = None
        for col in cols:
            if (cols[col].get('drop', False) is False and
               (cols[col].get('rename') != 'Year')):
                if (api_has_col) is True:
                    ic(f'DOUBLE COL IN API:{api}')
                    ic(cols[col])
                    ic(cols[prev_col])
                api_has_col = True
                prev_col = col
                count_col += 1
        update_dict = {DATA_COL: prev_col,
                       f'{LEGACY}.{DATA_COL_LEGACY}': False}

        dbc.update_doc(db_nm=dbc.API_DB,
                       collect_nm=API_COLLECT,
                       filters={API_ID: api_id},
                       update_dict=update_dict)

    ic(count_api)
    ic(count_col)


if __name__ == '__main__':
    main()
