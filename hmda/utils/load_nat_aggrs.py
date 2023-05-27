import data.db_connect as dbc
import hmda.aggr_query as agq
import hmda.utils.load_aggrs as ldagr
import hmda.flds_descrs as fldsd

US = "USA"


def create_nat_aggrs():
    years = [2018, 2019, 2020, 2021]
    LIMIT = 999999999
    for year in years:
        yearly_aggregate = {fldsd.YEAR: year, fldsd.COUNTRY: US}
        projection = {fldsd.STATE: 0, fldsd.YEAR: 0}
        filters = {fldsd.STATE: {'$exists': True}, fldsd.YEAR: year}
        docs = dbc.select(db_nm=dbc.HMDA_DB, collect_nm=agq.AGGR_COLLECTION,
                          filters=filters, limit=LIMIT, proj=projection,
                          no_id=True)
        for doc in docs:
            for val in doc:
                if (val in yearly_aggregate):
                    yearly_aggregate[val] += doc[val]
                else:
                    yearly_aggregate[val] = doc[val]

        print(f'Aggregate of {year} complete')
        dbc.insert_doc(db_nm=dbc.HMDA_DB, collect_nm=agq.AGGR_COLLECTION,
                       doc=yearly_aggregate)


def main():
    create_nat_aggrs()


if __name__ == '__main__':
    main()
