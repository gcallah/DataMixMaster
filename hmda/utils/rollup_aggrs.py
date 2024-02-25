import backendcore.data.db_connect as dbc

import geo_data.geo_entities as gutil
from geo_data.region_consts import REGION

import hmda.aggr_query as agq
import hmda.flds_descrs as fldsd
import hmda.flds_interface as fldsi
import hmda.utils.aggr_util_flds as agf

FLDS_TO_NA = [fldsd.AVG_LTV, fldsd.MED_LOAN_AMT, fldsd.LIN_MED_DEBT_TO_INC]


def create_rollup_aggrs(field=None, level=None, years=fldsd.YEARS):
    '''
    Create national aggregate for bucketed fields.
    If a single field is passed in, only it will be aggregated.
    Additionally, it can take a aggregation level. This level determines what
    region type will have its aggregates calculated. IE a level of Country
    will aggregate based on the values from the regions. A level of region
    will aggregate based on the values from the divisions.
    '''
    LIMIT = 999999999

    levels = gutil.get_all_of_lvl(level)

    for curr_level in levels:
        print('-=-=-=-=-=-=-=--=-=-=-=-')
        print(f'Currently processing {curr_level}')
        for year in years:
            print(f'In year {year}')
            yearly_aggregate = {}
            sub_code = gutil.get_sub_lvl_code(level)

            if field is not None:
                projection = {}
                headers = fldsi.get_all_col_hdr(field)
                for header in headers:
                    projection[header] = 1
            else:
                projection = {fldsd.STATE: 0, fldsd.YEAR: 0, sub_code: 0}
                yearly_aggregate = {fldsd.YEAR: year,
                                    gutil.get_lvl_code(level): curr_level}

            sub_fields = gutil.get_all_sub_lvls(level=level,
                                                codes=[curr_level])
            print(f'{sub_code=}')
            print(f'{sub_fields=}')
            filters = {sub_code: {'$in': sub_fields}, fldsd.YEAR: year}
            print(f'{filters=}')

            docs = dbc.select(db_nm=dbc.HMDA_DB,
                              collect_nm=agq.AGGR_COLLECTION,
                              filters=filters,
                              limit=LIMIT,
                              proj=projection,
                              no_id=True)
            for doc in docs:
                for val in doc:
                    if val not in FLDS_TO_NA:
                        if (val in yearly_aggregate):
                            yearly_aggregate[val] += doc[val]
                        else:
                            yearly_aggregate[val] = doc[val]
                    else:
                        yearly_aggregate[val] = fldsd.NA

            print(f'Aggregate of {year} complete')
            print(f'{yearly_aggregate=}')
            if field is not None:
                filters = {fldsd.YEAR: year, level: curr_level}
                dbc.update_doc(db_nm=dbc.HMDA_DB,
                               collect_nm=agq.AGGR_COLLECTION,
                               filters=filters,
                               update_dict=yearly_aggregate)
            else:
                dbc.insert_doc(db_nm=dbc.HMDA_DB,
                               collect_nm=agq.AGGR_COLLECTION,
                               doc=yearly_aggregate)


def main():
    create_rollup_aggrs(level=agf.CNTRY, years=[2022])


if __name__ == '__main__':
    main()
