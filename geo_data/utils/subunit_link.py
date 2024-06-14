import backendcore.data.db_connect as dbc


def insert_link(db, collect, query_mod, base_url, link_str, link_fld):
    for unit in query_mod.get_choices():
        subunit_link = f'{base_url}{unit}'
        print(f'{subunit_link=}')
        fld_val = f'[{link_str}]({subunit_link})'
        print(f'{fld_val=}')
        dbc.update_fld(db, collect,
                       {'code': unit},
                       link_fld, fld_val)
