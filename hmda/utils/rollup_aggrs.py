import data.db_connect as dbc
import geo_data.division_query as dvq
import geo_data.region_query as rgq
import geo_data.state_query as stq

import hmda.aggr_query as agq
import hmda.flds_descrs as fldsd
import hmda.flds_interface as fldsi
import hmda.utils.aggr_flds as agf

US = "USA"


def get_all_sub_levels(level=None, codes=None):
    '''
    Finds all sub regions within a certain region. IE: Regions in the country,
    divisions in a region, states in a region.
    '''

    if (level == agf.REGION):
        if (codes is None):
            regs = rgq.fetch_dict()
        for reg in regs:
            print('-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-')
            print(f'In region {reg}')
            divs = dvq.fetch_dict(reg)
            for div in divs:
                print('!!!!!!!!!!!!!!')
                print(f'In division {div}')

    if (level == agf.DIVISION):
        divs = []
        if (codes is None):
            divs = dvq.fetch_dict()
            print('ran this')
            print(divs)
        else:
            for code in codes:
                divs.append(dvq.fetch_dict(code))

        for div in divs:
            print(stq.fetch_dict(div))


def create_nat_aggrs(field=None, level=None):
    '''
    Create national aggregate for bucketed fields.
    If a single field is passed in, only it will be aggregated.
    Additionally, it can take a region, and a aggregation region field.
    Region determines what region will have its aggregates calculated,
    and aggregation region will determine from where it is being aggregated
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
    # create_nat_aggrs(field=fldsd.ETHN)
    get_all_sub_levels(level=agf.DIVISION)


if __name__ == '__main__':
    main()
