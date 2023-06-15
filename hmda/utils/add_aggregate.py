import data.db_connect as dbc
import hmda.flds_descrs as fldsd
import hmda.aggr_query as agq
import data.states as st


def add_aggr_fld(states):
    dbc.connectDB()

    field = fldsd.LTV
    field_name = field + "_average"

    for state in states:
        print(f'Creating aggregate for: {state}')
        PIPELINE = [{"$match": {field: {'$ne': {"$type": "string"},
                     '$lt': 150}}},
                    {'$group': {'_id': (f'${fldsd.YEAR}'),
                     (field_name): {'$avg': f'${field}'}}}]

        docs = dbc.aggregate(db_nm=dbc.HMDA_DB,
                             collect_nm=state,
                             pipeline=PIPELINE)
        for doc in docs:
            year = doc['_id']
            filters = {fldsd.YEAR: year, fldsd.STATE: state}
            dbc.update_fld(db_nm=dbc.HMDA_DB,
                           collect_nm=agq.AGGR_COLLECTION,
                           fld_nm=field_name,
                           filters=filters, fld_val=doc[field_name])
    return True


def main():
    STATES = st.fetch_state_codes()
    add_aggr_fld(states=STATES)


if __name__ == '__main__':
    main()
