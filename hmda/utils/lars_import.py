import hmda.flds_descrs as fldsd

header = open("lars_headers.csv")
headers = header.readline().rstrip('\n').split(',')


def get_derived_race(mortgage):
    app_1 = mortgage[fldsd.APP_RACE1]
    app_2 = mortgage[fldsd.APP_RACE2]
    app_3 = mortgage[fldsd.APP_RACE3]
    app_4 = mortgage[fldsd.APP_RACE4]
    app_5 = mortgage[fldsd.APP_RACE5]
    co_app_1 = mortgage[fldsd.CO_APP_RACE1]
    co_app_2 = mortgage[fldsd.CO_APP_RACE2]
    co_app_3 = mortgage[fldsd.CO_APP_RACE3]
    co_app_4 = mortgage[fldsd.CO_APP_RACE4]
    co_app_5 = mortgage[fldsd.CO_APP_RACE5]
    if co_app_5 in [6,7,8,'']:
        print('NO CO APPLICANT RACE')
        print(fldsd.HMDA_FIELDS[fldsd.APP_RACE1]['choices'][int(app_1)])
        #print(f'Applicant race is: {fldsd.HMDA_FIELDS.APP_RACE1[app_1]}')
    else:
        print(f'Co-applicant race is: {co_app_1}')
            

    return


def convert_lars(file):
    all_mtgs = []
    for line in file:
        mortgage = {}
        values = line.rstrip('\n').split(',')
        count = 0
        for val in values:
            mortgage[headers[count]] = val
            count += 1

        # Going through the missing headers

        # Derived MSA-MD is found by
        mortgage[fldsd.MSA_MD] = 0

        # Conforming Loan Limit is found by
        mortgage[fldsd.CON_LOAN_LIM] = 0

        # Derived Loan Product Type is found by
        mortgage[fldsd.PROD_TYPE] = 0

        # Derived Dwelling Category is found by
        mortgage[fldsd.DWELL_CAT] = 0

        # Derived Ethnicity is found by summarizing the ethnicities of the
        # applicant and co-applicants
        mortgage[fldsd.ETHN] = 0

        # Derived Race is found by
        mortgage[fldsd.RACE] = get_derived_race(mortgage)

        # Derived Sex is found by
        mortgage[fldsd.SEX] = 0

        # Tract Population is found by
        mortgage[fldsd.TRACT_POP] = 0

        # Tract Minority Population Percent is found by
        mortgage[fldsd.TRACT_MIN_POP] = 0

        # ffiec_msa_md_median_family_income is found by
        mortgage[fldsd.MSA_MED_FAM_INC] = 0

        # tract_to_msa_income_percentage is found by
        mortgage[fldsd.TRACT_TO_INC] = 0

        # tract_owner_occupied_units is found by
        mortgage[fldsd.OWNER_UNITS] = 0

        # tract_one_to_four_family_homes is found by
        mortgage[fldsd.TRACT_FOUR_FAM] = 0

        # tract_median_age_of_housing_units is found by
        mortgage[fldsd.TRACT_MED_AGE] = 0

        all_mtgs.append(mortgage)

    return all_mtgs


def main():
    file = open("../raw_data/2022_mlar_test.csv")
    convert_lars(file)


if __name__ == '__main__':
    main()
