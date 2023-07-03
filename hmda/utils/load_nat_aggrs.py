import data.db_connect as dbc

import hmda.aggr_query as agq
import hmda.flds_descrs as fldsd
import hmda.flds_interface as fldsi

US = "USA"


def create_nat_aggrs(field=None):
    '''
    Create national aggregate for bucketed fields.
    If a single field is passed in, only it will be aggregated.
    '''
    years = fldsd.YEARS
    LIMIT = 999999999
    for year in years:

        yearly_aggregate = {}

        if field is not None:
            projection = {}
            headers = fldsi.get_all_col_hdr(field)
            for header in headers:
                projection[header] = 1
        else:
            projection = {fldsd.STATE: 0, fldsd.YEAR: 0}
            yearly_aggregate = {fldsd.YEAR: year, fldsd.COUNTRY: US}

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
        if field is not None:
            filters = {fldsd.YEAR: year, fldsd.COUNTRY: US}
            dbc.update_doc(db_nm=dbc.HMDA_DB, collect_nm=agq.AGGR_COLLECTION,
                           filters=filters, update_dict=yearly_aggregate)
        else:
            dbc.insert_doc(db_nm=dbc.HMDA_DB, collect_nm=agq.AGGR_COLLECTION,
                           doc=yearly_aggregate)


def main():
    create_nat_aggrs(field=fldsd.ETHN)


if __name__ == '__main__':
    main()
