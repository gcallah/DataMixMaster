import data.db_connect as dbc
import hmda.flds_descrs as fldsd


def _add_leading_(length, string):
    # Add enough leading 0s to the string to reach the matched length
    return ((length - len(string))*'0' + string)


def fix_ints():
    dbc.connectDB()

    states = []
    with open('state_codes.txt') as file:
        for line in file:
            states.append(line.rstrip())
    states = ['AK']

    for state in states:
        print(f'Working on state {state}')
        proj_flds = [fldsd.COUNTY, fldsd.MSA_MD, fldsd.CENSUS_TRACT]
        docs = dbc.select(db_nm=dbc.HMDA_DB, collect_nm=state, proj=proj_flds)
        for doc in docs:
            doc_id = dbc._create_id_filter(doc[dbc.DB_ID]['$oid'])
            county_str = str(doc[fldsd.COUNTY])
            msa_str = str(doc[fldsd.MSA_MD])
            census_str = str(doc[fldsd.CENSUS_TRACT])
            update_dict = {fldsd.COUNTY: _add_leading_(fldsd.COUNTY_LEN, county_str),
                           fldsd.MSA_MD: _add_leading_(fldsd.MSA_MD_LEN, msa_str),
                           fldsd.CENSUS_TRACT: _add_leading_(fldsd.CENSUS_TRACT_LEN, census_str)}
            dbc.update_doc(dbc.HMDA_DB, state, filters=doc_id,
                           update_dict=update_dict)


def main():
    fix_ints()


if __name__ == '__main__':
    main()
