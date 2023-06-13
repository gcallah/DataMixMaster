import data.db_connect as dbc
import hmda.flds_descrs as fldsd
import hmda.aggr_query as agq

# EXAMPLE ACTUAL MONGO COMMAND:


def add_aggr_fld(states):
    dbc.connectDB()

    field = fldsd.LTV
    field_name = field + "_average"

    for state in states:
        PIPELINE = [{"$match": {field: {'$ne': {"$type": "string"},
                     '$lt': 150}}},
                    {'$group': {'_id': (f'${fldsd.YEAR}'),
                     (field_name): {'$avg': f'${field}'}}}]

        docs = dbc.aggregate(db_nm=dbc.HMDA_DB,
                             collect_nm=state,
                             pipeline=PIPELINE)
        for doc in docs:
            print(doc)
            year = doc['_id']
            filters = {fldsd.YEAR: year, fldsd.STATE: state}
            dbc.update_fld(db_nm=dbc.HMDA_DB,
                           collect_nm=agq.AGGR_COLLECTION,
                           fld_nm=field_name,
                           filters=filters, fld_val=doc[field_name])
    return True


def main():
    print(add_aggr_fld(states=["AL"]))


if __name__ == '__main__':
    main()
