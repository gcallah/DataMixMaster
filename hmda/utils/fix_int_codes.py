import data.db_connect as dbc
import hmda.flds_descrs as fldsd


def _add_leading_(length, string):
    # Add enough leading 0s to the string to reach the matched length
    return ((length - len(string))*'0' + string)


def handle_field(doc, key, length, update_dict):
    doc_str = str(doc[key])
    if (doc_str != 'NA'):
        update_dict[key] = _add_leading_(length, doc_str)
    return update_dict


def fix_ints(states=None, years=None):
    dbc.connectDB()

    if (states is None):
        states = []
        with open('state_codes.txt') as file:
            for line in file:
                states.append(line.rstrip())

    if (years is None):
        years = [2018, 2019, 2020, 2021]

    for state in states:
        print(f'Working on state {state}')
        for year in years:
            print(f'Working on state {state} in the year {year}')
            fltrs = {fldsd.YEAR: year}
            proj_flds = [fldsd.COUNTY, fldsd.MSA_MD, fldsd.CENSUS_TRACT]
            docs = dbc.select(db_nm=dbc.HMDA_DB, collect_nm=state,
                              filters=fltrs, proj=proj_flds, limit=99999999)
            print('Select complete')
            count = 0
            for doc in docs:
                count += 1
                print(f'Working on document #{count}', end='\r')
                doc_id = dbc.create_id_filter(doc[dbc.DB_ID])
                update_dict = {}

                handle_field(doc, fldsd.COUNTY, fldsd.COUNTY_LEN, update_dict)
                handle_field(doc, fldsd.MSA_MD, fldsd.MSA_MD_LEN, update_dict)
                handle_field(doc, fldsd.CENSUS_TRACT, fldsd.CENSUS_TRACT_LEN,
                             update_dict)

                dbc.update_doc(dbc.HMDA_DB, state, filters=doc_id,
                               update_dict=update_dict)


def main():
    fix_ints()


if __name__ == '__main__':
    main()
