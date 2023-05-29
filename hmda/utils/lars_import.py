import header_diff as hdiff
import hmda.flds_descrs as fldsd

file = open("../raw_data/2022_mlar_test.csv")
header = open("lars_headers.csv")


headers = header.readline().rstrip('\n').split(',')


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

    # Derived Ethnicity is found by
    mortgage[fldsd.ETHN] = 0 

    # Derived Race is found by
    mortgage[fldsd.RACE] = 0 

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
    
print(all_mtgs)
