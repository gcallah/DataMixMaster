import data.db_connect as dbc
import hmda.flds_descrs as fldsd


def fix_ints():
    dbc.connectDB()

    states = []
    with open('state_codes.txt') as file:
        for line in file:
            states.append(line.rstrip())

    for state in states:
        print(f'Working on state {state}')
        proj_flds = [fldsd.COUNTY]
        docs = dbc.select(db_nm=dbc.HMDA_DB, collect_nm=state, proj=proj_flds)
        for doc in docs:
            doc_id = dbc._create_id_filter(doc[dbc.DB_ID]['$oid'])
            doc_str = str(doc[fldsd.COUNTY])
            update_dict = {fldsd.COUNTY: ((5 - len(doc_str))*'0' + doc_str)}
            dbc.update_doc(dbc.HMDA_DB, state, filters=doc_id,
                           update_dict=update_dict)


def main():
    fix_ints()


if __name__ == '__main__':
    main()
