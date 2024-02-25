import backendcore.data.db_connect as dbc
import geo_data.division_query as divq
import geo_data.geo_entities as gent
import geo_data.region_query as regq
import geo_data.state_query as stq
from geo_data.region_consts import REGION_CODE


import hmda.flds_descrs as fldsd
import hmda.flds_interface as fldsi
import hmda.state_query_form as sqf
import hmda.utils.aggr_util_flds as agf

AGGR_COLLECTION = 'aggregates'

TEST_STATE = ["AL"]
TEST_FLDS = [fldsd.ACTION, fldsd.PURCH_TYPE]

TEST_AGGRS = [
    {
      "name": "AK",
      "code_type": "state",
      "code": "AK",
      "data": [
        {
          "activity_year": 2019,
          "Loan Amount: Under $70,000":
          ("[2158](None/HMDA/Raw/results?state_code=AK&activity_year=2019&lo"
           "an_amount=0)"),
          "Loan Amount: $150,000 - $300,000":
          ("[14827](None/HMDA/Raw/results?state_code=AK&activity_year=2019&lo"
           "an_amount=150000)"),
          "Loan Amount: $300,000 - $726,000":
          ("[10143](None/HMDA/Raw/results?state_code=AK&activity_year=2019&lo"
           "an_amount=300000)"),
          "Loan Amount: $70,000 - $150,000":
          ("[3669](None/HMDA/Raw/results?state_code=AK&activity_year=2019&loa"
           "n_amount=70000)"),
          "Loan Amount: Over $726,000":
          ("[171](None/HMDA/Raw/results?state_code=AK&activity_year=2019&loan"
           "_amount=726000)"),
        },
        {
          "activity_year": 2020,
          "Loan Amount: Under $70,000":
          ("[1704](None/HMDA/Raw/results?state_code=AK&activity_year=2020&loa"
           "n_amount=0)"),
          "Loan Amount: $150,000 - $300,000":
          ("[24773](None/HMDA/Raw/results?state_code=AK&activity_year=2020&lo"
           "an_amount=150000)"),
          "Loan Amount: $300,000 - $726,000":
          ("[19043](None/HMDA/Raw/results?state_code=AK&activity_year=2020&lo"
           "an_amount=300000)"),
          "Loan Amount: $70,000 - $150,000":
          ("[5042](None/HMDA/Raw/results?state_code=AK&activity_year=2020&loa"
           "n_amount=70000)"),
          "Loan Amount: Over $726,000":
          ("[348](None/HMDA/Raw/results?state_code=AK&activity_year=2020&loan"
           "_amount=726000)"),
        },
        {
          "activity_year": 2021,
          "Loan Amount: Under $70,000":
          ("[1510](None/HMDA/Raw/results?state_code=AK&activity_year=2021&loan"
           "_amount=0)"),
          "Loan Amount: $150,000 - $300,000":
          ("[24790](None/HMDA/Raw/results?state_code=AK&activity_year=2021&lo"
           "an_amount=150000)"),
          "Loan Amount: $300,000 - $726,000":
          ("[20735](None/HMDA/Raw/results?state_code=AK&activity_year=2021&lo"
           "an_amount=300000)"),
          "Loan Amount: $70,000 - $150,000":
          ("[5195](None/HMDA/Raw/results?state_code=AK&activity_year=2021&loa"
           "n_amount=70000)"),
          "Loan Amount: Over $726,000":
          ("[549](None/HMDA/Raw/results?state_code=AK&activity_year=2021&loa"
           "n_amount=726000)"),
        },
        {
          "activity_year": 2018,
          "Loan Amount: Under $70,000":
          ("[1888](None/HMDA/Raw/results?state_code=AK&activity_year=2018&lo"
           "an_amount=0)"),
          "Loan Amount: $150,000 - $300,000":
          ("[13069](None/HMDA/Raw/results?state_code=AK&activity_year=2018&lo"
           "an_amount=150000)"),
          "Loan Amount: $300,000 - $726,000":
          ("[7755](None/HMDA/Raw/results?state_code=AK&activity_year=2018&lo"
           "an_amount=300000)"),
          "Loan Amount: $70,000 - $150,000":
          ("[3893](None/HMDA/Raw/results?state_code=AK&activity_year=2018&lo"
           "an_amount=70000)"),
          "Loan Amount: Over $726,000":
          ("[166](None/HMDA/Raw/results?state_code=AK&activity_year=2018&lo"
           "an_amount=726000)"),
        },
        {
          "activity_year": 2022,
          "Loan Amount: Under $70,000":
          ("[1637](None/HMDA/Raw/results?state_code=AK&activity_year=2022&lo"
           "an_amount=0)"),
          "Loan Amount: $150,000 - $300,000":
          ("[10743](None/HMDA/Raw/results?state_code=AK&activity_year=2022&lo"
           "an_amount=150000)"),
          "Loan Amount: $300,000 - $726,000":
          ("[12691](None/HMDA/Raw/results?state_code=AK&activity_year=2022&lo"
           "an_amount=300000)"),
          "Loan Amount: $70,000 - $150,000":
          ("[3216](None/HMDA/Raw/results?state_code=AK&activity_year=2022&lo"
           "an_amount=70000)"),
          "Loan Amount: Over $726,000":
          ("[499](None/HMDA/Raw/results?state_code=AK&activity_year=2022&lo"
           "an_amount=726000)"),
        }
        ]
    }
]

EXCLUDE_FLDS = [fldsd.STATE, fldsd.YEAR, fldsd.CENSUS_TRACT]


def get_aggr_flds():
    aggr_flds = []
    for fld_nm in sqf.get_fld_names():
        if fld_nm not in EXCLUDE_FLDS:
            aggr_flds.append(fld_nm)
    return aggr_flds


AGGR_NM = 'name'
AGGR_DATA = 'data'


GEO_LEVEL = 'code_type'
CODE = 'code'


def update_to_md(aggrs, origin):
    for aggr in aggrs:
        st = aggr[CODE]
        for year in aggr[AGGR_DATA]:
            year_val = year[fldsd.YEAR]
            for fld in year:
                if (fldsi.is_bucketed_aggr(fld) and
                   aggr[GEO_LEVEL] == agf.STATE):
                    vals = fldsi.col_hdr_rev_lookup(fld)
                    value = year[fld]
                    fld_nm = vals[fldsi.REV_FLD_NM]
                    fld_val = vals[fldsi.REV_FLD_VAL]
                    link = f'{origin}/HMDA/Raw/results?{fldsd.STATE}={st}' \
                           f'&{fldsd.YEAR}={year_val}&{fld_nm}={fld_val}'
                    year[fld] = f'[{value}]({link}' \
                                f' "View all {value} mortgages matching ' \
                                f'this criteria: {fld}")'
    return aggrs


def fetch_geo_group_docs(sub_groups, code, proj_flds, naming_func):
    """
    Creates the geo_group dictionary that contains its name, as well as its
    list of dictionaries of values. Each dictionary represents a single year.
    """
    aggr = []

    for sub_group in sub_groups:
        fltr = {code: sub_group}
        docs = dbc.select(db_nm=dbc.HMDA_DB, collect_nm=AGGR_COLLECTION,
                          filters=fltr, proj=proj_flds, no_id=True)
        name = naming_func(sub_group)
        for year in docs:
            flds_to_update = {}
            for field in year:
                col_hdr = fldsi.get_col_hdr_from_db_nm(field)
                if (col_hdr is not field):
                    flds_to_update[field] = col_hdr
            for fld in flds_to_update:
                col_hdr = flds_to_update[fld]
                year[col_hdr] = year[fld]
                year.pop(fld)
        aggr.append({AGGR_NM: name, GEO_LEVEL: gent.get_lvl_from_code(code),
                     CODE: sub_group, AGGR_DATA: docs})

    return aggr


def validate_params(flds: list, states: list, nation: bool, regions: list,
                    divisions: list) -> bool:
    """
    Validates the parameters for fetch_aggr_data
    """
    for fld in flds:
        if not fldsi.is_valid_fld(fld):
            raise ValueError(f'Invalid field: {fld}')

    for reg in regions:
        if not regq.is_valid(reg):
            raise ValueError(f'Invalid region: {reg}')

    for div in divisions:
        if not divq.is_valid(div):
            raise ValueError(f'Invalid division: {div}')

    for st in states:
        if not stq.is_valid(st):
            raise ValueError(f'Invalid state: {st}')

    return True


def fetch_docs(proj_flds: list, states: list, nations: list, regions: list,
               divisions: list) -> list:
    """
    Fetches the individual aggregate docs and combines them into a list
    """
    nat_aggr = fetch_geo_group_docs(nations,
                                    fldsd.COUNTRY,
                                    proj_flds,
                                    lambda x: agf.US)

    reg_aggr = fetch_geo_group_docs(regions,
                                    REGION_CODE,
                                    proj_flds,
                                    lambda reg: (regq.get_choices()[reg] +
                                                 ' ' + agf.REG_DISP))

    div_aggr = fetch_geo_group_docs(divisions,
                                    agf.DIV_CODE,
                                    proj_flds,
                                    lambda div: (divq.get_choices()[div] +
                                                 ' ' + agf.DIV_DISP))
    state_aggr = fetch_geo_group_docs(states,
                                      fldsd.STATE,
                                      proj_flds,
                                      lambda st: st)

    aggregates = nat_aggr + reg_aggr + div_aggr + state_aggr

    return aggregates


def fetch_aggr_data(flds: list = [], states: list = [], nation: bool = False,
                    regions: list = [], divisions: list = []) -> list:
    """
    Updating the aggregate format to match the form/field/data format of
    geo data
    """
    dbc.connectDB()

    temp_def = 'default'

    validate_params(flds=flds, states=states, nation=nation, regions=regions,
                    divisions=divisions)

    if temp_def in regions:
        regions.remove(temp_def)
    if temp_def in divisions:
        divisions.remove(temp_def)
    if temp_def in states:
        states.remove(temp_def)

    proj_flds = [fldsd.YEAR]
    for field in flds:
        proj_flds.extend(fldsi.get_all_db_name(field))

    nations = []
    if nation in [True, 'true']:
        nations = [agf.US]

    aggregates = fetch_docs(proj_flds, states, nations, regions, divisions)

    return aggregates


def main():
    print(divq.get_choices())


if __name__ == '__main__':
    main()
