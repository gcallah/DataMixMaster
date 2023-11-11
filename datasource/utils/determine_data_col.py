import data.db_connect as dbc
from api_data.api_query import (API_COLLECT)

from icecream import ic


def main():
    dbc.connectDB()
    apis = dbc.select_cursor(db_nm=dbc.API_DB,
                             collect_nm=API_COLLECT,
                             filters={'cols':{'$exists':True},
                                      'active':True},
                             limit=99999999999)
    count_api = 0
    count_col = 0
    for api in apis:
        count_api += 1
        cols = api['cols']
        api_has_col = False
        for col in cols:
            if(cols[col].get('drop', False) == False and
            (cols[col].get('rename') != 'Year')):
                if(api_has_col) == True:
                    ic(f'DOUBLE COL IN API:{api}')
                    ic(cols[col])
                    ic(cols[prev_col])
                api_has_col = True
                prev_col = col
                count_col += 1

    ic(count_api)
    ic(count_col)

if __name__ == '__main__':
    main()


