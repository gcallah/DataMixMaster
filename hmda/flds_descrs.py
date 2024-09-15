from backendcore.data.form_filler import (
    CHOICES,
    DESCR,
    DISP_NAME,
    HI_VAL,
    LOW_VAL,
    MID_VAL,
)

from backendcore.data.fields import (
    FLD_TYPE,
    FLOAT,
    GRAPH,
    HIDDEN,
    HOVER,
    INT,
    JUSTIFICATION,
    LINE,
    LINK,
    LINK_ACTIVATE,
    NO_SORT,
    RIGHT,
    STR,
    VAL,
)

from common.api_consts import (STATE_CODE)
from backendcore.data.db_connect import MAX_DB_INT

from api_server.consts import (
    CENSUS_TRACTS,
    GEO_DATA,
    MSA,
    RETRIEVE,
    USCNT,
)

# Let's match the HMDA field names.
YEAR = 'activity_year'
STATE = STATE_CODE
CENSUS_TRACT = 'census_tract'
CENSUS_TRACT_LEN = 11
LTV = 'loan_to_value_ratio'
AVG_LTV = 'average_loan_to_value_ratio'
LOAN_AMT = 'loan_amount'
MED_LOAN_AMT = 'median_loan_amount'
INT_RATE = 'interest_rate'
COUNTY = 'county_code'
COUNTY_LEN = 5
COUNTRY = 'country'
PROD_TYPE = 'derived_loan_product_type'
PURPOSE = 'loan_purpose'
RACE = 'derived_race'
ACTION = 'action_taken'
PURCH_TYPE = 'purchaser_type'
INCOME = 'income'
APP_SEX_OBS = 'applicant_sex_observed'
CO_APP_SEX_OBS = 'co-applicant_sex_observed'
DENIAL_REASON1 = 'denial_reason-1'
DENIAL_REASON2 = 'denial_reason-2'
DENIAL_REASON3 = 'denial_reason-3'
DENIAL_REASON4 = 'denial_reason-4'
AUS3 = 'aus-3'
AUS4 = 'aus-4'
AUS5 = 'aus-5'
ETHN = 'derived_ethnicity'
APP_ETHN1 = 'applicant_ethnicity-1'
APP_ETHN2 = 'applicant_ethnicity-2'
APP_ETHN3 = 'applicant_ethnicity-3'
APP_ETHN4 = 'applicant_ethnicity-4'
APP_ETHN5 = 'applicant_ethnicity-5'
CO_APP_ETHN1 = 'co-applicant_ethnicity-1'
CO_APP_ETHN2 = 'co-applicant_ethnicity-2'
CO_APP_ETHN3 = 'co-applicant_ethnicity-3'
CO_APP_ETHN4 = 'co-applicant_ethnicity-4'
CO_APP_ETHN5 = 'co-applicant_ethnicity-5'
APP_ETHN_OBS = 'applicant_ethnicity_observed'
CO_APP_ETHN_OBS = 'co-applicant_ethnicity_observed'
NUM_APP_RACES = 5
APP_RACE_PREFIX = 'applicant_race-'
APP_RACE1 = APP_RACE_PREFIX + '1'
APP_RACE2 = APP_RACE_PREFIX + '2'
APP_RACE3 = APP_RACE_PREFIX + '3'
APP_RACE4 = APP_RACE_PREFIX + '4'
APP_RACE5 = APP_RACE_PREFIX + '5'
CO_APP_RACE1 = 'co-applicant_race-1'
CO_APP_RACE2 = 'co-applicant_race-2'
CO_APP_RACE3 = 'co-applicant_race-3'
CO_APP_RACE4 = 'co-applicant_race-4'
CO_APP_RACE5 = 'co-applicant_race-5'
APP_RACE_OBS = 'applicant_race_observed'
CO_APP_RACE_OBS = 'co-applicant_race_observed'
INC_DIV_AMI = 'income_div_ami'
MSA_MD = 'derived_msa-md'
MSA_MD_LEN = 5
CON_LOAN_LIM = 'conforming_loan_limit'
DWELL_CAT = 'derived_dwelling_category'
SEX = 'derived_sex'
TRACT_POP = 'tract_population'
TRACT_MIN_POP = 'tract_minority_population_percent'
MSA_MED_FAM_INC = 'ffiec_msa_md_median_family_income'
TRACT_TO_INC = 'tract_to_msa_income_percentage'
OWNER_UNITS = 'tract_owner_occupied_units'
TRACT_FOUR_FAM = 'tract_one_to_four_family_homes'
TRACT_MED_AGE = 'tract_median_age_of_housing_units'
DEBT_TO_INC = 'debt_to_income_ratio'
LIN_MED_DEBT_TO_INC = 'linear_median_debt_to_income_ratio'

# Races
AMIN_ALNAT = 'American Indian or Alaska Native'
ASIAN = 'Asian'
BLK_AA = 'Black or African American'
HWI_PI = 'Native Hawaiian or Other Pacific Islander'
TWO_MORE_RACE = '2 or more minority races'
FREE_FORM_TXT = 'Free Form Text Only'
JOINT = 'Joint'
WHITE = 'White'
RACE_NA = 'Race Not Available'

# Ethnicities
HISP = 'Hispanic or Latino'
N_HISP = 'Not Hispanic or Latino'
ETHN_NA = 'Ethnicity Not Available'

# Denial Races
DENIAL_DEBT_TO_INCOME = 'Debt-to-income ratio'
DENIAL_EMPLOYMENT = 'Employment history'
DENIAL_CREDIT = 'Credit history'
DENIAL_COLLATERAL = 'Collateral'
DENIAL_INSUFFICIENT_CASH = 'Insufficient cash (downpayment, closing costs)'
DENIAL_UNVERIFIABLE = 'Unverifiable information'
DENIAL_INCOMPLETE = 'Credit application incomplete'
DENIAL_MORTGAGE_DENIED = 'Mortgage insurance denied'
DENIAL_OTHER = 'Other'
DENIAL_NA = 'Not applicable'


YEARS = [2018, 2019, 2020, 2021, 2022]

# field characteristics:
LTV_DISP_NAME = 'LTV'  # To test get_disp_name()

EXEMPT = 'exempt'

TEST_RACE = ASIAN
TEST_AGGR_FLD = AVG_LTV
TEST_RAW_FLD = LTV

LTV_0_DESCR = 'Under 65%'
LTV_SAMPLE_VALUE = 67.45

NA = 'NA'

ABREV = 'abbreviation'
UNITS = 'units'
COLLEC_TYPE = 'collection_type'
AGGR = 'aggregate'
SUPERSET = 'superset'
DB_NAME = 'db_name'

HMDA_FIELDS = {
    YEAR: {
        DISP_NAME: 'Year',
        DESCR: 'The calendar year the data submission covers',
        FLD_TYPE: STR,
        NO_SORT: True,
        CHOICES: {
            2018: {DESCR: '2018', },
            2019: {DESCR: '2019', },
            2020: {DESCR: '2020', },
            2021: {DESCR: '2021', },
            2022: {DESCR: '2022', },
        },
    },
    PURCH_TYPE: {
        DISP_NAME: 'Purchaser Type',
        DESCR: 'Type of entity purchasing a covered loan from the institution',
        FLD_TYPE: INT,
        CHOICES: {
            0: {DESCR: 'Not applicable', },
            1: {DESCR: 'Fannie Mae', },
            2: {DESCR: 'Ginnie Mae', },
            3: {DESCR: 'Freddie Mac', },
            4: {DESCR: 'Farmer Mac', },
            5: {DESCR: 'Private securitizer', },
            6: {
                DESCR: 'Commercial bank, savings bank, or savings assoc',
            },
            71: {
                DESCR: 'Credit union, mortgage company, or finance company',
            },
            72: {DESCR: 'Life insurance company', },
            8: {DESCR: 'Affiliate institution', },
            9: {DESCR: 'Other type of purchaser', },
        },
        DB_NAME: 'purch_type',
    },
    ACTION: {
        DISP_NAME: 'Action Taken',
        DESCR: 'The action taken on the covered loan or application',
        FLD_TYPE: INT,
        CHOICES: {
            1: {DESCR: 'Loan originated', },
            2: {DESCR: 'Application approved but not accepted', },
            3: {DESCR: 'Application denied', },
            4: {DESCR: 'Application withdrawn by applicant', },
            5: {DESCR: 'File closed for incompleteness', },
            6: {DESCR: 'Purchased loan', },
            7: {DESCR: 'Preapproval request denied', },
            8: {DESCR: 'Preapproval request approved but not accepted', },
        },
        DB_NAME: 'action',
    },
    RACE: {
        DISP_NAME: 'Race',
        DESCR: 'Single aggregated race categorization derived from '
               + 'applicant/borrower and co-applicant/co-borrower race fields',
        FLD_TYPE: INT,
        CHOICES: {
            AMIN_ALNAT: {DESCR: AMIN_ALNAT},
            ASIAN: {DESCR: ASIAN},
            BLK_AA: {DESCR: BLK_AA},
            HWI_PI: {DESCR: HWI_PI},
            WHITE: {DESCR: WHITE},
            TWO_MORE_RACE: {DESCR: TWO_MORE_RACE},
            JOINT: {DESCR: JOINT},
            FREE_FORM_TXT: {DESCR: FREE_FORM_TXT},
            RACE_NA: {DESCR: RACE_NA},
        },
        DB_NAME: 'race',
    },
    PURPOSE: {
        DISP_NAME: 'Purpose',
        DESCR: 'The purpose of the covered loan or application',
        FLD_TYPE: INT,
        CHOICES: {
            1: {DESCR: 'Home purchase', },
            2: {DESCR: 'Home improvement', },
            31: {DESCR: 'Refinancing', },
            32: {DESCR: 'Cash-out refinancing', },
            4: {DESCR: 'Other purpose', },
            5: {DESCR: 'Not applicable', },
        },
        DB_NAME: 'purpose',
    },
    PROD_TYPE: {
        DISP_NAME: 'Product Type',
        DESCR: 'Derived loan product type from Loan Type and Lien Status '
               + 'fields for easier querying of specific records',
        FLD_TYPE: INT,
        CHOICES: {
            'Conventional:First Lien': {DESCR: 'Conventional:First Lien'},
            'FHA:First Lien': {DESCR: 'FHA:First Lien'},
            'VA:First Lien': {DESCR: 'VA:First Lien'},
            'FSA/RHS:First Lien': {DESCR: 'FSA/RHS:First Lien'},
            'Conventional:Subordinate Lien': {
                DESCR: 'Conventional:Subordinate Lien'
            },
            'FHA:Subordinate Lien': {DESCR: 'FHA:Subordinate Lien'},
            'VA:Subordinate Lien': {DESCR: 'VA:Subordinate Lien'},
            'FSA/RHS:Subordinate Lien': {DESCR: 'FSA/RHS:Subordinate Lien'},
        },
        DB_NAME: 'prod_type',
    },
    LTV: {
        DISP_NAME: LTV_DISP_NAME,
        DESCR: 'The ratio of the total amount of debt secured by the '
               + 'property to the value of the property relied on in '
               + 'making the credit decision.',
        ABREV: 'LTV',
        UNITS: 'Percentage',
        FLD_TYPE: INT,
        CHOICES: {
            0: {
                DESCR: LTV_0_DESCR,
                LOW_VAL: 0,
                HI_VAL: 64.99,
            },
            65: {
                DESCR: '65% to 70%',
                LOW_VAL: 65,
                HI_VAL: 69.99,
            },
            70: {
                DESCR: '70% to 75%',
                LOW_VAL: 70,
                HI_VAL: 74.99,
            },
            75: {
                DESCR: '75% to 80%',
                LOW_VAL: 75,
                HI_VAL: 79.99,
            },
            80: {
                DESCR: '80% to 85%',
                LOW_VAL: 80,
                HI_VAL: 84.99,
            },
            85: {
                DESCR: '85% to 90%',
                LOW_VAL: 85,
                HI_VAL: 89.99,
            },
            90: {
                DESCR: '90% to 95%',
                LOW_VAL: 90,
                HI_VAL: 94.99,
            },
            95: {
                DESCR: '95% to 100%',
                LOW_VAL: 95,
                HI_VAL: 99.99,
            },
            100: {
                DESCR: 'Over 100%',
                LOW_VAL: 100,
                HI_VAL: MAX_DB_INT,
            },
        },
        DB_NAME: 'ltv',
    },
    AVG_LTV: {
        DISP_NAME: 'Avg. LTV',
        DESCR: 'Average mortgage loan to house value percentage for the '
               'geographical area.',
        FLD_TYPE: INT,
        HIDDEN: True,
        GRAPH: LINE,
        COLLEC_TYPE: AGGR,
    },
    LOAN_AMT: {
        DISP_NAME: 'Loan Amount',
        DESCR: 'The amount of the covered loan, or the amount applied for',
        ABREV: 'LAMT',
        UNITS: 'Dollars',
        FLD_TYPE: INT,
        CHOICES: {
            0: {
                DESCR: 'Under $70,000',
                LOW_VAL: 0,
                HI_VAL: 69_999.99,
            },
            70_000: {
                DESCR: '$70,000 - $150,000',
                LOW_VAL: 70_000,
                HI_VAL: 149_999.99,
            },
            150_000: {
                DESCR: '$150,000 - $300,000',
                LOW_VAL: 150_000,
                HI_VAL: 299_999.99,
            },
            300_000: {
                DESCR: '$300,000 - $726,000',
                LOW_VAL: 300_000,
                HI_VAL: 725_000.99,
            },
            726_000: {
                DESCR: 'Over $726,000',
                LOW_VAL: 726_000,
                HI_VAL: MAX_DB_INT,
            },
        },
        DB_NAME: 'loan_amt',
    },
    MED_LOAN_AMT: {
        DISP_NAME: 'Median Loan Amount',
        DESCR: 'The median value of all loans in the geographical area.',
        HIDDEN: True,
        GRAPH: LINE,
        FLD_TYPE: INT,
        COLLEC_TYPE: AGGR,
    },
    INT_RATE: {
        DISP_NAME: 'Interest Rate',
        DESCR: 'The interest rate for the covered loan or application',
        FLD_TYPE: INT,
        CHOICES: {
            0: {
                DESCR: '0% - 1%',
                LOW_VAL: 0.000,
                HI_VAL: .999,
            },
            1: {
                DESCR: '1% - 2%',
                LOW_VAL: 1.000,
                HI_VAL: 1.999,
            },
            2: {
                DESCR: '2% - 3%',
                LOW_VAL: 2.000,
                HI_VAL: 2.999,
            },
            3: {
                DESCR: '3% - 4%',
                LOW_VAL: 3.000,
                HI_VAL: 3.999,
            },
            4: {
                DESCR: '4% - 5%',
                LOW_VAL: 4.000,
                HI_VAL: 4.999,
            },
            5: {
                DESCR: '5% - 6%',
                LOW_VAL: 5.000,
                HI_VAL: 5.999,
            },
            6: {
                DESCR: 'Greater than 6%',
                LOW_VAL: 6.000,
                HI_VAL: MAX_DB_INT,
            },
        },
        DB_NAME: 'int_rate',
    },
    INCOME: {
        # the data is in $1000s!
        DISP_NAME: 'Income',
        DESCR: 'The gross annual income, in thousands of '
               + 'dollars, relied on in making the credit '
               + 'decision, or if a credit decision was '
               + 'not made, the gross annual income relied '
               + 'on in processing the application',
        FLD_TYPE: INT,
        CHOICES: {
            0: {
                DESCR: 'Under $50,000',
                LOW_VAL: 0.000,
                HI_VAL: 49.99,
            },
            50: {
                DESCR: '$50,000 - $75,000',
                LOW_VAL: 50,
                HI_VAL: 74.99,
            },
            75: {
                DESCR: '$75,000 - $100,000',
                LOW_VAL: 75,
                HI_VAL: 99.99,
            },
            100: {
                DESCR: '$100,000 - $150,000',
                LOW_VAL: 100,
                HI_VAL: 149.99,
            },
            150: {
                DESCR: '$150,000 - $200,000',
                LOW_VAL: 150,
                HI_VAL: 199.99,
            },
            200: {
                DESCR: 'Greater than $200,000',
                LOW_VAL: 200,
                HI_VAL: MAX_DB_INT,
            },
        },
        DB_NAME: 'income',
    },
    INC_DIV_AMI: {
        DISP_NAME: 'Income / AMI',
        JUSTIFICATION: RIGHT,
        DESCR: "Applicant's income divided by the area median income",
    },
    DEBT_TO_INC: {
        DISP_NAME: 'Debt to Income Ratio',
        DESCR: 'The ratio, as a percentage, of the applicant’s '
               + 'or borrower’s total monthly debt to the total '
               + 'monthly income relied on in making the credit decision',
        ABREV: 'DTI',
        JUSTIFICATION: RIGHT,
        UNITS: 'Percentage',
        CHOICES: {
            0: {
                DESCR: '<20%',
                LOW_VAL: 0.00,
                MID_VAL: 9.99,
                HI_VAL: 19.99,
            },
            20: {
                DESCR: '20%-<30%',
                LOW_VAL: 20.00,
                MID_VAL: 24.99,
                HI_VAL: 9.99,
            },
            30: {
                DESCR: '30%-<36%',
                LOW_VAL: 30.00,
                MID_VAL: 32.99,
                HI_VAL: 35.99,
            },
            36: {
                DESCR: 36,
                LOW_VAL: 36.00,
                MID_VAL: 36.49,
                HI_VAL: 36.99,
            },
            37: {
                DESCR: 37,
                LOW_VAL: 37.00,
                MID_VAL: 37.49,
                HI_VAL: 37.99,
            },
            38: {
                DESCR: 38,
                LOW_VAL: 38.00,
                MID_VAL: 38.49,
                HI_VAL: 38.99,
            },
            39: {
                DESCR: 39,
                LOW_VAL: 39.00,
                MID_VAL: 39.49,
                HI_VAL: 39.99,
            },
            40: {
                DESCR: 40,
                LOW_VAL: 40.00,
                MID_VAL: 40.49,
                HI_VAL: 40.99,
            },
            41: {
                DESCR: 41,
                LOW_VAL: 41.00,
                MID_VAL: 41.49,
                HI_VAL: 41.99,
            },
            42: {
                DESCR: 42,
                LOW_VAL: 42.00,
                MID_VAL: 42.49,
                HI_VAL: 42.99,
            },
            43: {
                DESCR: 43,
                LOW_VAL: 43.00,
                MID_VAL: 43.49,
                HI_VAL: 43.99,
            },
            44: {
                DESCR: 44,
                LOW_VAL: 44.00,
                MID_VAL: 44.49,
                HI_VAL: 44.99,
            },
            45: {
                DESCR: 45,
                LOW_VAL: 45.00,
                MID_VAL: 45.49,
                HI_VAL: 45.99,
            },
            46: {
                DESCR: 46,
                LOW_VAL: 46.00,
                MID_VAL: 46.49,
                HI_VAL: 46.99,
            },
            47: {
                DESCR: 47,
                LOW_VAL: 47.00,
                MID_VAL: 47.49,
                HI_VAL: 47.99,
            },
            48: {
                DESCR: 48,
                LOW_VAL: 48.00,
                MID_VAL: 48.49,
                HI_VAL: 48.99,
            },
            49: {
                DESCR: 49,
                LOW_VAL: 49.00,
                MID_VAL: 49.49,
                HI_VAL: 49.99,
            },
            50: {
                DESCR: '50%-60%',
                LOW_VAL: 50.00,
                MID_VAL: 54.99,
                HI_VAL: 59.99,
            },
            60: {
                DESCR: '>60%',
                LOW_VAL: 60,
                # MID_VAL: 9.99,
                # HI_VAL: 19.99,
            },
        },
        DB_NAME: 'debt_to_inc',
    },
    LIN_MED_DEBT_TO_INC: {
        DISP_NAME: 'Median Debt to Income Ratio',
        DESCR: 'The median debt to income % for all loans in the geographical'
               ' area. Calculated using a linear median.',
        HIDDEN: True,
        GRAPH: LINE,
        COLLEC_TYPE: AGGR,
        FLD_TYPE: INT,
    },
    STATE: {
        DISP_NAME: 'State',
        DESCR: 'Two-letter state code',
    },
    COUNTY: {
        DISP_NAME: 'County',
        DESCR: 'State/county FIPS code',
        # For the moment we will hard-code this, while thinking
        # about how not to hard-code it.
        LINK: f'/{GEO_DATA}/{USCNT}/{RETRIEVE}/{VAL}',
        LINK_ACTIVATE: HOVER,
    },
    'lei': {
        DISP_NAME: 'LEI',
        DESCR: 'A financial institution’s Legal Entity Identifier',
    },
    MSA_MD: {
        DISP_NAME: 'MSA-MD',
        DESCR: 'The 5-digit derived MSA (metropolitan statistical area) '
               + 'or MD (metropolitan division) code. An MSA/MD is an '
               + 'area that has at least one urbanized area of 50,000 '
               + 'or more population.',
        LINK: f'/{GEO_DATA}/{MSA}/{RETRIEVE}/{VAL}',
        LINK_ACTIVATE: HOVER,
    },
    'census_tract': {
        DISP_NAME: 'Census Tract',
        DESCR: 'Eleven-digit census tract number',
        # For the moment we will hard-code this, while thinking
        # about how not to hard-code it.
        LINK: f'/{GEO_DATA}/{CENSUS_TRACTS}/{RETRIEVE}/{VAL}',
        LINK_ACTIVATE: HOVER,
    },
    DWELL_CAT: {
        DISP_NAME: 'Dwelling Category',
        DESCR: 'Derived dwelling type from Construction Method and '
               + 'Total Units fields for easier querying of '
               + 'specific records',
    },
    CON_LOAN_LIM: {
        DISP_NAME: 'GSE Conforming?',
        DESCR: 'Indicates whether the reported loan amount '
               + 'exceeds the GSE conforming loan limit',
    },
    ETHN: {
        DISP_NAME: 'Ethnicity',
        DESCR: 'Single aggregated ethnicity categorization derived '
               + 'from applicant/borrower and '
               + 'co-applicant/co-borrower ethnicity fields',
        FLD_TYPE: INT,
        CHOICES: {
            HISP: {DESCR: HISP},
            N_HISP: {DESCR: N_HISP},
            ETHN_NA: {DESCR: ETHN_NA},
            JOINT: {DESCR: JOINT},
            FREE_FORM_TXT: {DESCR: FREE_FORM_TXT},
        },
        DB_NAME: 'ethn',
    },
    SEX: {
        DISP_NAME: 'Sex',
        DESCR: 'Single aggregated sex categorization derived from '
               + 'applicant/borrower and co-applicant/co-borrower sex fields'
    },
    'preapproval': {
        DISP_NAME: 'Preapproval',
        DESCR: 'Whether the covered loan or application involved a request '
               + 'for a preapproval of a home purchase loan '
               + 'under a preapproval program',
        CHOICES: {
            1: {DESCR: 'Preapproval requested'},
            2: {DESCR: 'Preapproval not requested'},
        },
        DB_NAME: 'preapproval',
    },
    'loan_type': {
        DISP_NAME: 'Loan Type',
        DESCR: 'The type of covered loan or application',
        CHOICES: {
            1: {DESCR: 'Conventional (not insured or guaranteed by '
                       + 'FHA, VA, RHS, or FSA)'},
            2: {DESCR: 'Federal Housing Administration insured (FHA)'},
            3: {DESCR: 'Veterans Affairs guaranteed (VA)'},
            4: {DESCR: 'USDA Rural Housing Service or '
                       + 'Farm Service Agency guaranteed (RHS or FSA)'},
        },
        DB_NAME: 'loan_type',
    },
    'lien_status': {
        DISP_NAME: 'Lien Status',
        DESCR: 'Lien status of the property securing the covered loan, '
               + 'or in the case of an application, proposed to secure '
               + 'the covered loan',
        CHOICES: {
            1: {DESCR: 'Secured by a first lien'},
            2: {DESCR: 'Secured by a subordinate lien'},
        },
        DB_NAME: 'lien_status',
    },
    'reverse_mortgage': {
        DISP_NAME: 'Reverse Mortgage',
        DESCR: 'Whether the covered loan or application '
               + 'is for a reverse mortgage',
        CHOICES: {
            1: {DESCR: 'Reverse mortgage'},
            2: {DESCR: 'Not a reverse mortgage'},
            1111: {DESCR: EXEMPT},
        },
        DB_NAME: 'REV_MORTG',
    },
    'open-end_line_of_credit': {
        DISP_NAME: 'Open-Ended Line of Credit?',
        DESCR: 'Whether the covered loan or application '
               + 'is for an open-end line of credit',
        CHOICES: {
            1: {DESCR: 'Open-end line of credit'},
            2: {DESCR: 'Not an open-end line of credit'},
            1111: {DESCR: EXEMPT},
        }
    },
    'business_or_commercial_purpose': {
        DISP_NAME: 'Business or Commercial?',
        DESCR: 'Whether the covered loan or application '
               + 'is primarily for a business or commercial purpose',
        CHOICES: {
            1: {DESCR: 'Primarily for a business or commercial purpose'},
            2: {DESCR: 'Not primarily for a business or commercial purpose'},
            1111: {DESCR: EXEMPT},
        }
    },
    'rate_spread': {
        DISP_NAME: 'Rate Spread',
        DESCR: 'The difference between the covered loan’s annual '
               + 'percentage rate (APR) and the '
               + 'average prime offer rate (APOR) for a comparable '
               + 'transaction as of the date the interest rate is set'
    },
    'hoepa_status': {
        DISP_NAME: 'HOEPA Status',
        DESCR: 'Whether the covered loan is a high-cost mortgage',
        CHOICES: {
            1: {DESCR: 'High-cost mortgage'},
            2: {DESCR: 'Not a high-cost mortgage'},
            3: {DESCR: 'Not applicable'},
        }
    },
    'total_loan_costs': {
        DISP_NAME: 'Total Loan Costs',
        DESCR: 'The amount, in dollars, of total loan costs',
        FLD_TYPE: FLOAT,
    },
    'total_points_and_fees': {
        DISP_NAME: 'Total Points and Fees',
        DESCR: 'The total points and fees, in $, '
               + 'charged in connection with the covered loan',
    },
    'origination_charges': {
        DISP_NAME: 'Origination Charges',
        DESCR: 'The total of all itemized amounts, in $, '
               + 'that are designated borrower-paid at or before closing',
        FLD_TYPE: FLOAT,
    },
    'discount_points': {
        DISP_NAME: 'Discount Points',
        DESCR: 'The points paid, in $, to the creditor '
               + 'to reduce the interest rate',
        FLD_TYPE: FLOAT,
    },
    'lender_credits': {
        DISP_NAME: 'Lender Credits',
        DESCR: 'The amount, in $, of lender credits',
        FLD_TYPE: FLOAT,
    },
    'loan_term': {
        DISP_NAME: 'Loan Term',
        DESCR: 'The number of months after which the legal obligation '
               + 'will mature or terminate, or would have '
               + 'matured or terminated',
        FLD_TYPE: INT,
    },
    'prepayment_penalty_term': {
        DISP_NAME: 'Prepayment Penalty Term',
        DESCR: 'The term, in months, of any prepayment penalty',
    },
    'intro_rate_period': {
        DISP_NAME: 'Intro Rate Period',
        DESCR: 'The number of months, or proposed number of months '
               + 'in the case of an application, until the first '
               + 'date the interest rate may change after closing '
               + 'or account opening',
    },
    'negative_amortization': {
        DISP_NAME: 'Negative Amortization?',
        DESCR: 'Whether the contractual terms include, or would '
               + 'have included, a term that would cause the '
               + 'covered loan to be a negative amortization loan',
        CHOICES: {
            1: {DESCR: 'Negative amortization'},
            2: {DESCR: 'No negative amortization'},
            1111: {DESCR: 'Exempt'},
        }
    },
    'interest_only_payment': {
        DISP_NAME: 'Interest-Only Payment?',
        DESCR: 'Whether the contractual terms include, '
               + 'or would have included, interest-only payments',
        CHOICES: {
            1: {DESCR: 'Interest-only payments'},
            2: {DESCR: 'No interest-only payments'},
            1111: {DESCR: 'Exempt'},
        }
    },
    'balloon_payment': {
        DISP_NAME: 'Balloon Payment?',
        DESCR: 'Whether the contractual terms include, '
               + 'or would have included, a balloon payment',
        CHOICES: {
            1: {DESCR: 'Balloon payment'},
            2: {DESCR: 'No balloon payment'},
            1111: {DESCR: 'Exempt'},
        },
    },
    'other_nonamortizing_features': {
        DISP_NAME: 'Other Non-Amortizing Features',
        DESCR: 'Whether the contractual terms include, '
               + 'or would have included, any term, other '
               + 'than those described in Paragraphs '
               + '1003.4(a)(27)(i), (ii), and (iii) that '
               + 'would allow for payments other than '
               + 'fully amortizing payments during the loan term',
        CHOICES: {
            1: {DESCR: 'Other non-fully amortizing features'},
            2: {DESCR: 'No other non-fully amortizing features'},
            1111: {DESCR: 'Exempt'},
        }
    },
    'property_value': {
        DISP_NAME: 'Property Value',
        DESCR: 'The value of the property securing the covered '
               + 'loan or, in the case of an application, '
               + 'proposed to secure the covered loan, '
               + 'relied on in making the credit decision',
    },
    'construction_method': {
        DISP_NAME: 'Construction Method',
        DESCR: 'Construction method for the dwelling',
        CHOICES: {
            1: {DESCR: 'Site-built'},
            2: {DESCR: 'Manufactured home'},
        }
    },
    'occupancy_type': {
        DISP_NAME: 'Occupancy Type',
        DESCR: 'Occupancy type for the dwelling',
        CHOICES: {
            1: {DESCR: 'Principal residence'},
            2: {DESCR: 'Second residence'},
            3: {DESCR: 'Investment property'},
        }
    },
    'manufactured_home_secured_property_type': {
        DISP_NAME: 'Manufactured Home Secured Property Type',
        DESCR: 'Whether the covered loan or application is, '
               + 'or would have been, secured by a manufactured '
               + 'home and land, or by a manufactured home and not land',
        CHOICES: {
            1: {DESCR: 'Manufactured home and land'},
            2: {DESCR: 'Manufactured home and not land'},
            3: {DESCR: 'Not applicable'},
            1111: {DESCR: 'Exempt'},
        }
    },
    'manufactured_home_land_property_interest': {
        DISP_NAME: 'Manufactured Home Land Property Interest',
        DESCR: 'The applicant’s or borrower’s land '
               + 'property interest in the land on '
               + 'which a manufactured home is, or will be, located',
        CHOICES: {
            1: {DESCR: 'Direct ownership'},
            2: {DESCR: 'Indirect ownership'},
            3: {DESCR: 'Paid leasehold'},
            4: {DESCR: 'Unpaid leasehold'},
            5: {DESCR: 'Not applicable'},
            1111: {DESCR: 'Exempt'}
        }
    },
    'total_units': {
        DISP_NAME: 'Total Units',
        DESCR: 'The number of individual dwelling units related '
               + 'to the property securing the covered loan or, '
               + 'in the case of an application, '
               + 'proposed to secure the covered loan'
    },
    'ageapplicant': {
        DISP_NAME: 'Applicant Age',
        DESCR: 'The age of the applicant'
    },
    'multifamily_affordable_units': {
        DISP_NAME: 'Multifamily Affordable Units',
        DESCR: 'Reported values as a percentage, rounded '
               + 'to the nearest whole number, of the '
               + 'value reported for Total Units'
    },
    'applicant_credit_score_type': {
        DISP_NAME: 'Applicant Credit Score Type',
        DESCR: 'The name and version of the credit scoring '
               + 'model used to generate the credit score, '
               + 'or scores, relied on in making the credit decision',
        CHOICES: {
            1: {DESCR: 'Equifax Beacon 5.0'},
            2: {DESCR: 'Experian Fair Isaac'},
            3: {DESCR: 'FICO Risk Score Classic 04'},
            4: {DESCR: 'FICO Risk Score Classic 98'},
            5: {DESCR: 'VantageScore 2.0'},
            6: {DESCR: 'VantageScore 3.0'},
            7: {DESCR: 'More than one credit scoring model'},
            8: {DESCR: 'Other credit scoring model'},
            9: {DESCR: 'Not applicable'},
            1111: {DESCR: 'Exempt'}
        }
    },
    'co-applicant_credit_score_type': {
        DISP_NAME: 'Co-Applicant Credit Score Type',
        DESCR: 'The name and version of the credit scoring '
               + 'model used to generate the credit score, '
               + 'or scores, relied on in making the credit decision',
        CHOICES: {
            1: {DESCR: 'Equifax Beacon 5.0'},
            2: {DESCR: 'Experian Fair Isaac'},
            3: {DESCR: 'FICO Risk Score Classic 04'},
            4: {DESCR: 'FICO Risk Score Classic 98'},
            5: {DESCR: 'VantageScore 2.0'},
            6: {DESCR: 'VantageScore 3.0'},
            7: {DESCR: 'More than one credit scoring model'},
            8: {DESCR: 'Other credit scoring model'},
            9: {DESCR: 'Not applicable'},
            10: {DESCR: 'No co-applicant'},
            1111: {DESCR: 'Exempt'}
        }
    },
    APP_ETHN1: {
        DISP_NAME: ' Applicant Ethnicity 1',
        DESCR: 'Ethnicity of the applicant or borrower',
        CHOICES: {
            1: {DESCR: 'Hispanic or Latino'},
            11: {DESCR: 'Mexican'},
            12: {DESCR: 'Puerto Rican'},
            13: {DESCR: 'Cuban'},
            14: {DESCR: 'Other Hispanic or Latino'},
            2: {DESCR: 'Not Hispanic or Latino'},
            3: {DESCR: 'Information not provided by '
                       + 'applicant in mail, internet, '
                       + 'or telephone application'},
            4: {DESCR: 'Not applicable'}
        }
    },
    APP_ETHN2: {
        DISP_NAME: 'Applicant Ethnicity 2',
        DESCR: 'Ethnicity of the applicant or borrower',
        CHOICES: {
            1: {DESCR: 'Hispanic or Latino'},
            11: {DESCR: 'Mexican'},
            12: {DESCR: 'Puerto Rican'},
            13: {DESCR: 'Cuban'},
            14: {DESCR: 'Other Hispanic or Latino'},
            2: {DESCR: 'Not Hispanic or Latino'},
            3: {DESCR: 'Information not provided by '
                       + 'applicant in mail, internet, '
                       + 'or telephone application'},
            4: {DESCR: 'Not applicable'}
        }
    },
    APP_ETHN3: {
        DISP_NAME: 'Applicant Ethnicity 3',
        DESCR: 'Ethnicity of the applicant or borrower',
        CHOICES: {
            1: {DESCR: 'Hispanic or Latino'},
            11: {DESCR: 'Mexican'},
            12: {DESCR: 'Puerto Rican'},
            13: {DESCR: 'Cuban'},
            14: {DESCR: 'Other Hispanic or Latino'},
            2: {DESCR: 'Not Hispanic or Latino'},
            3: {DESCR: 'Information not provided by '
                       + 'applicant in mail, internet, '
                       + 'or telephone application'},
            4: {DESCR: 'Not applicable'}
        }
    },
    APP_ETHN4: {
        DISP_NAME: 'Applicant Ethnicity 4',
        DESCR: 'Ethnicity of the applicant or borrower',
        CHOICES: {
            1: {DESCR: 'Hispanic or Latino'},
            11: {DESCR: 'Mexican'},
            12: {DESCR: 'Puerto Rican'},
            13: {DESCR: 'Cuban'},
            14: {DESCR: 'Other Hispanic or Latino'},
            2: {DESCR: 'Not Hispanic or Latino'},
            3: {DESCR: 'Information not provided by '
                       + 'applicant in mail, internet, '
                       + 'or telephone application'},
            4: {DESCR: 'Not applicable'}
        }
    },
    APP_ETHN5: {
        DISP_NAME: 'Applicant Ethnicity 5',
        DESCR: 'Ethnicity of the applicant or borrower',
        CHOICES: {
            1: {DESCR: 'Hispanic or Latino'},
            11: {DESCR: 'Mexican'},
            12: {DESCR: 'Puerto Rican'},
            13: {DESCR: 'Cuban'},
            14: {DESCR: 'Other Hispanic or Latino'},
            2: {DESCR: 'Not Hispanic or Latino'},
            3: {DESCR: 'Information not provided by '
                       + 'applicant in mail, internet, '
                       + 'or telephone application'},
            4: {DESCR: 'Not applicable'},
        }
    },
    CO_APP_ETHN1: {
        DISP_NAME: 'Co-Applicant Ethnicity 1',
        DESCR: 'Ethnicity of the first co-applicant or borrower',
        CHOICES: {
            1: {DESCR: 'Hispanic or Latino'},
            11: {DESCR: 'Mexican'},
            12: {DESCR: 'Puerto Rican'},
            13: {DESCR: 'Cuban'},
            14: {DESCR: 'Other Hispanic or Latino'},
            2: {DESCR: 'Not Hispanic or Latino'},
            3: {DESCR: 'Information not provided by '
                       + 'applicant in mail, internet, '
                       + 'or telephone application'},
            4: {DESCR: 'Not applicable'},
            5: {DESCR: 'No co-applicant'},
        }
    },
    CO_APP_ETHN2: {
        DISP_NAME: 'Co-Applicant Ethnicity 2',
        DESCR: 'Ethnicity of the first co-applicant or borrower',
        CHOICES: {
            1: {DESCR: 'Hispanic or Latino'},
            11: {DESCR: 'Mexican'},
            12: {DESCR: 'Puerto Rican'},
            13: {DESCR: 'Cuban'},
            14: {DESCR: 'Other Hispanic or Latino'},
            2: {DESCR: 'Not Hispanic or Latino'},
            3: {DESCR: 'Information not provided by '
                       + 'applicant in mail, internet, '
                       + 'or telephone application'},
            4: {DESCR: 'Not applicable'},
            5: {DESCR: 'No co-applicant'},
        }
    },
    CO_APP_ETHN3: {
        DISP_NAME: 'Co-Applicant Ethnicity 3',
        DESCR: 'Ethnicity of the first co-applicant or borrower',
        CHOICES: {
            1: {DESCR: 'Hispanic or Latino'},
            11: {DESCR: 'Mexican'},
            12: {DESCR: 'Puerto Rican'},
            13: {DESCR: 'Cuban'},
            14: {DESCR: 'Other Hispanic or Latino'},
            2: {DESCR: 'Not Hispanic or Latino'},
            3: {DESCR: 'Information not provided by '
                       + 'applicant in mail, internet, '
                       + 'or telephone application'},
            4: {DESCR: 'Not applicable'},
            5: {DESCR: 'No co-applicant'},
        }
    },
    CO_APP_ETHN4: {
        DISP_NAME: 'Co-Applicant Ethnicity 4',
        DESCR: 'Ethnicity of the first co-applicant or borrower',
        CHOICES: {
            1: {DESCR: 'Hispanic or Latino'},
            11: {DESCR: 'Mexican'},
            12: {DESCR: 'Puerto Rican'},
            13: {DESCR: 'Cuban'},
            14: {DESCR: 'Other Hispanic or Latino'},
            2: {DESCR: 'Not Hispanic or Latino'},
            3: {DESCR: 'Information not provided by '
                       + 'applicant in mail, internet, '
                       + 'or telephone application'},
            4: {DESCR: 'Not applicable'},
            5: {DESCR: 'No co-applicant'},
        }
    },
    CO_APP_ETHN5: {
        DISP_NAME: 'Co-Applicant Ethnicity 5',
        DESCR: 'Ethnicity of the first co-applicant or borrower',
        CHOICES: {
            1: {DESCR: 'Hispanic or Latino'},
            11: {DESCR: 'Mexican'},
            12: {DESCR: 'Puerto Rican'},
            13: {DESCR: 'Cuban'},
            14: {DESCR: 'Other Hispanic or Latino'},
            2: {DESCR: 'Not Hispanic or Latino'},
            3: {DESCR: 'Information not provided by '
                       + 'applicant in mail, internet, '
                       + 'or telephone application'},
            4: {DESCR: 'Not applicable'},
            5: {DESCR: 'No co-applicant'},
        }
    },
    APP_ETHN_OBS: {
        DISP_NAME: 'Applicant Ethnicity Observed',
        DESCR: 'Whether the ethnicity of the applicant or '
               + 'borrower was collected on the basis of visual '
               + 'observation or surname',
        CHOICES: {
            1: {DESCR: 'Collected on the basis of '
                       + 'visual observation or surname'},
            2: {DESCR: 'Not collected on the basis of '
                       + 'visual observation or surname'},
            3: {DESCR: 'Not applicable'}
        }
    },
    CO_APP_ETHN_OBS: {
        DISP_NAME: 'Co-Applicant Ethnicity Observed',
        DESCR: 'Whether the ethnicity of the first '
               + 'co-applicant or co-borrower was collected '
               + 'on the basis of visual observation or surname',
        CHOICES: {
            1: {DESCR: 'Collected on the basis of '
                       + 'visual observation or surname'},
            2: {DESCR: 'Not collected on the basis of '
                       + 'visual observation or surname'},
            3: {DESCR: 'Not applicable'},
            4: {DESCR: 'No co-applicant'}
        }
    },
    APP_RACE1: {
        DISP_NAME: 'Applicant Race 1',
        DESCR: 'Race of the applicant or borrower',
        CHOICES: {
            1: {DESCR: 'American Indian or Alaska Native'},
            2: {DESCR: 'Asian'},
            21: {DESCR: 'Asian Indian'},
            22: {DESCR: 'Chinese'},
            23: {DESCR: 'Filipino'},
            24: {DESCR: 'Japanese'},
            25: {DESCR: 'Korean'},
            26: {DESCR: 'Vietnamese'},
            27: {DESCR: 'Other Asian'},
            3: {DESCR: 'Black or African American'},
            4: {DESCR: 'Native Hawaiian or Other Pacific Islander'},
            41: {DESCR: 'Native Hawaiian'},
            42: {DESCR: 'Guamanian or Chamorro'},
            43: {DESCR: 'Samoan'},
            44: {DESCR: 'Other Pacific Islander'},
            5: {DESCR: 'White'},
            6: {DESCR: 'Information not provided by applicant '
                       + 'in mail, internet, or telephone application'},
            7: {DESCR: 'Not applicable'}
        }
    },
    APP_RACE2: {
        DISP_NAME: 'Applicant Race 2',
        DESCR: 'Race of the applicant or borrower',
        CHOICES: {
            1: {DESCR: 'American Indian or Alaska Native'},
            2: {DESCR: 'Asian'},
            21: {DESCR: 'Asian Indian'},
            22: {DESCR: 'Chinese'},
            23: {DESCR: 'Filipino'},
            24: {DESCR: 'Japanese'},
            25: {DESCR: 'Korean'},
            26: {DESCR: 'Vietnamese'},
            27: {DESCR: 'Other Asian'},
            3: {DESCR: 'Black or African American'},
            4: {DESCR: 'Native Hawaiian or Other Pacific Islander'},
            41: {DESCR: 'Native Hawaiian'},
            42: {DESCR: 'Guamanian or Chamorro'},
            43: {DESCR: 'Samoan'},
            44: {DESCR: 'Other Pacific Islander'},
            5: {DESCR: 'White'},
            6: {DESCR: 'Information not provided by applicant '
                       + 'in mail, internet, or telephone application'},
            7: {DESCR: 'Not applicable'}
        }
    },
    APP_RACE3: {
        DISP_NAME: 'Applicant Race 3',
        DESCR: 'Race of the applicant or borrower',
        CHOICES: {
            1: {DESCR: 'American Indian or Alaska Native'},
            2: {DESCR: 'Asian'},
            21: {DESCR: 'Asian Indian'},
            22: {DESCR: 'Chinese'},
            23: {DESCR: 'Filipino'},
            24: {DESCR: 'Japanese'},
            25: {DESCR: 'Korean'},
            26: {DESCR: 'Vietnamese'},
            27: {DESCR: 'Other Asian'},
            3: {DESCR: 'Black or African American'},
            4: {DESCR: 'Native Hawaiian or Other Pacific Islander'},
            41: {DESCR: 'Native Hawaiian'},
            42: {DESCR: 'Guamanian or Chamorro'},
            43: {DESCR: 'Samoan'},
            44: {DESCR: 'Other Pacific Islander'},
            5: {DESCR: 'White'},
            6: {DESCR: 'Information not provided by applicant '
                       + 'in mail, internet, or telephone application'},
            7: {DESCR: 'Not applicable'}
        }
    },
    APP_RACE4: {
        DISP_NAME: 'Applicant Race 4',
        DESCR: 'Race of the applicant or borrower',
        CHOICES: {
            1: {DESCR: 'American Indian or Alaska Native'},
            2: {DESCR: 'Asian'},
            21: {DESCR: 'Asian Indian'},
            22: {DESCR: 'Chinese'},
            23: {DESCR: 'Filipino'},
            24: {DESCR: 'Japanese'},
            25: {DESCR: 'Korean'},
            26: {DESCR: 'Vietnamese'},
            27: {DESCR: 'Other Asian'},
            3: {DESCR: 'Black or African American'},
            4: {DESCR: 'Native Hawaiian or Other Pacific Islander'},
            41: {DESCR: 'Native Hawaiian'},
            42: {DESCR: 'Guamanian or Chamorro'},
            43: {DESCR: 'Samoan'},
            44: {DESCR: 'Other Pacific Islander'},
            5: {DESCR: 'White'},
            6: {DESCR: 'Information not provided by applicant '
                       + 'in mail, internet, or telephone application'},
            7: {DESCR: 'Not applicable'}
        }
    },
    APP_RACE5: {
        DISP_NAME: 'Applicant Race 5',
        DESCR: 'Race of the applicant or borrower',
        CHOICES: {
            1: {DESCR: 'American Indian or Alaska Native'},
            2: {DESCR: 'Asian'},
            21: {DESCR: 'Asian Indian'},
            22: {DESCR: 'Chinese'},
            23: {DESCR: 'Filipino'},
            24: {DESCR: 'Japanese'},
            25: {DESCR: 'Korean'},
            26: {DESCR: 'Vietnamese'},
            27: {DESCR: 'Other Asian'},
            3: {DESCR: 'Black or African American'},
            4: {DESCR: 'Native Hawaiian or Other Pacific Islander'},
            41: {DESCR: 'Native Hawaiian'},
            42: {DESCR: 'Guamanian or Chamorro'},
            43: {DESCR: 'Samoan'},
            44: {DESCR: 'Other Pacific Islander'},
            5: {DESCR: 'White'},
            6: {DESCR: 'Information not provided by applicant '
                       + 'in mail, internet, or telephone application'},
            7: {DESCR: 'Not applicable'},
        }
    },
    CO_APP_RACE1: {
        DISP_NAME: 'Co-Applicant Race 1',
        DESCR: 'Race of the co-applicant or co-borrower',
        CHOICES: {
            1: {DESCR: 'American Indian or Alaska Native'},
            2: {DESCR: 'Asian'},
            21: {DESCR: 'Asian Indian'},
            22: {DESCR: 'Chinese'},
            23: {DESCR: 'Filipino'},
            24: {DESCR: 'Japanese'},
            25: {DESCR: 'Korean'},
            26: {DESCR: 'Vietnamese'},
            27: {DESCR: 'Other Asian'},
            3: {DESCR: 'Black or African American'},
            4: {DESCR: 'Native Hawaiian or Other Pacific Islander'},
            41: {DESCR: 'Native Hawaiian'},
            42: {DESCR: 'Guamanian or Chamorro'},
            43: {DESCR: 'Samoan'},
            44: {DESCR: 'Other Pacific Islander'},
            5: {DESCR: 'White'},
            6: {DESCR: 'Information not provided by applicant '
                       + 'in mail, internet, or telephone application'},
            7: {DESCR: 'Not applicable'},
            8: {DESCR: 'No co-applicant'},
        }
    },
    CO_APP_RACE2: {
        DISP_NAME: 'Co-Applicant Race 2',
        DESCR: 'Race of the co-applicant or co-borrower',
        CHOICES: {
            1: {DESCR: 'American Indian or Alaska Native'},
            2: {DESCR: 'Asian'},
            21: {DESCR: 'Asian Indian'},
            22: {DESCR: 'Chinese'},
            23: {DESCR: 'Filipino'},
            24: {DESCR: 'Japanese'},
            25: {DESCR: 'Korean'},
            26: {DESCR: 'Vietnamese'},
            27: {DESCR: 'Other Asian'},
            3: {DESCR: 'Black or African American'},
            4: {DESCR: 'Native Hawaiian or Other Pacific Islander'},
            41: {DESCR: 'Native Hawaiian'},
            42: {DESCR: 'Guamanian or Chamorro'},
            43: {DESCR: 'Samoan'},
            44: {DESCR: 'Other Pacific Islander'},
            5: {DESCR: 'White'},
            6: {DESCR: 'Information not provided by applicant '
                       + 'in mail, internet, or telephone application'},
            7: {DESCR: 'Not applicable'},
            8: {DESCR: 'No co-applicant'},
        }
    },
    CO_APP_RACE3: {
        DISP_NAME: 'Co-Applicant Race 3',
        DESCR: 'Race of the co-applicant or co-borrower',
        CHOICES: {
            1: {DESCR: 'American Indian or Alaska Native'},
            2: {DESCR: 'Asian'},
            21: {DESCR: 'Asian Indian'},
            22: {DESCR: 'Chinese'},
            23: {DESCR: 'Filipino'},
            24: {DESCR: 'Japanese'},
            25: {DESCR: 'Korean'},
            26: {DESCR: 'Vietnamese'},
            27: {DESCR: 'Other Asian'},
            3: {DESCR: 'Black or African American'},
            4: {DESCR: 'Native Hawaiian or Other Pacific Islander'},
            41: {DESCR: 'Native Hawaiian'},
            42: {DESCR: 'Guamanian or Chamorro'},
            43: {DESCR: 'Samoan'},
            44: {DESCR: 'Other Pacific Islander'},
            5: {DESCR: 'White'},
            6: {DESCR: 'Information not provided by applicant '
                       + 'in mail, internet, or telephone application'},
            7: {DESCR: 'Not applicable'},
            8: {DESCR: 'No co-applicant'},
        }
    },
    CO_APP_RACE4: {
        DISP_NAME: 'Co-Applicant Race 4',
        DESCR: 'Race of the co-applicant or co-borrower',
        CHOICES: {
            1: {DESCR: 'American Indian or Alaska Native'},
            2: {DESCR: 'Asian'},
            21: {DESCR: 'Asian Indian'},
            22: {DESCR: 'Chinese'},
            23: {DESCR: 'Filipino'},
            24: {DESCR: 'Japanese'},
            25: {DESCR: 'Korean'},
            26: {DESCR: 'Vietnamese'},
            27: {DESCR: 'Other Asian'},
            3: {DESCR: 'Black or African American'},
            4: {DESCR: 'Native Hawaiian or Other Pacific Islander'},
            41: {DESCR: 'Native Hawaiian'},
            42: {DESCR: 'Guamanian or Chamorro'},
            43: {DESCR: 'Samoan'},
            44: {DESCR: 'Other Pacific Islander'},
            5: {DESCR: 'White'},
            6: {DESCR: 'Information not provided by applicant '
                       + 'in mail, internet, or telephone application'},
            7: {DESCR: 'Not applicable'},
            8: {DESCR: 'No co-applicant'},
        }
    },
    CO_APP_RACE5: {
        DISP_NAME: 'Co-Applicant Race 5',
        DESCR: 'Race of the co-applicant or co-borrower',
        CHOICES: {
            1: {DESCR: 'American Indian or Alaska Native'},
            2: {DESCR: 'Asian'},
            21: {DESCR: 'Asian Indian'},
            22: {DESCR: 'Chinese'},
            23: {DESCR: 'Filipino'},
            24: {DESCR: 'Japanese'},
            25: {DESCR: 'Korean'},
            26: {DESCR: 'Vietnamese'},
            27: {DESCR: 'Other Asian'},
            3: {DESCR: 'Black or African American'},
            4: {DESCR: 'Native Hawaiian or Other Pacific Islander'},
            41: {DESCR: 'Native Hawaiian'},
            42: {DESCR: 'Guamanian or Chamorro'},
            43: {DESCR: 'Samoan'},
            44: {DESCR: 'Other Pacific Islander'},
            5: {DESCR: 'White'},
            6: {DESCR: 'Information not provided by applicant '
                       + 'in mail, internet, or telephone application'},
            7: {DESCR: 'Not applicable'},
            8: {DESCR: 'No co-applicant'},
        }
    },
    APP_RACE_OBS: {
        DISP_NAME: 'Applicant Race Observed',
        DESCR: 'Whether the race of the applicant or borrower was '
               + 'collected on the basis of visual observation or surname',
        CHOICES: {
            1: {DESCR: 'Collected on the basis of visual '
                       + 'observation or surname'},
            2: {DESCR: 'Not collected on the basis of '
                       + 'visual observation or surname'},
            3: {DESCR: 'Not applicable'}
        }
    },
    CO_APP_RACE_OBS: {
        DISP_NAME: 'Co-Applicant Race Observed',
        DESCR: 'Whether the race of the first co-applicant or '
               + 'co-borrower was collected on the basis '
               + 'of visual observation or surname',
        CHOICES: {
            1: {DESCR: 'Collected on the basis of visual '
                       + 'observation or surname'},
            2: {DESCR: 'Not collected on the basis of '
                       + 'visual observation or surname'},
            3: {DESCR: 'Not applicable'},
            4: {DESCR: 'No co-applicant'}
        }
    },
    'applicant_sex': {
        DISP_NAME: 'Applicant Sex',
        DESCR: 'Sex of the applicant or borrower',
        CHOICES: {
            1: {DESCR: 'Male'},
            2: {DESCR: 'Female'},
            3: {DESCR: 'Information not provided by applicant in '
                       + 'mail, internet, or telephone application'},
            4: {DESCR: 'Not applicable'},
            6: {DESCR: 'Applicant selected both male and female'}
        }
    },
    'co-applicant_sex': {
        DISP_NAME: 'Co-Applicant Sex',
        DESCR: 'Sex of the first co-applicant or co-borrower',
        CHOICES: {
            1: {DESCR: 'Male'},
            2: {DESCR: 'Female'},
            3: {DESCR: 'Information not provided by applicant in '
                       + 'mail, internet, or telephone application'},
            4: {DESCR: 'Not applicable'},
            5: {DESCR: 'No co-applicant'},
            6: {DESCR: 'Co-applicant selected both male and female'}
        }
    },
    APP_SEX_OBS: {
        DISP_NAME: 'Applicant Sex Observed',
        DESCR: 'Whether the sex of the applicant or borrower was '
               + 'collected on the basis of visual observation or surname',
        CHOICES: {
            1: {DESCR: 'Collected on the basis of visual '
                       + 'observation or surname'},
            2: {DESCR: 'Not collected on the basis of '
                       + 'visual observation or surname'},
            3: {DESCR: 'Not applicable'}
        }
    },
    CO_APP_SEX_OBS: {
        DISP_NAME: 'Co-Applicant Sex Observed',
        DESCR: 'Whether the sex of the first co-applicant or co-borrower '
               + 'was collected on the basis of visual '
               + 'observation or surname',
        CHOICES: {
            1: {DESCR: 'Collected on the basis of visual '
                       + 'observation or surname'},
            2: {DESCR: 'Not collected on the basis of '
                       + 'visual observation or surname'},
            3: {DESCR: 'Not applicable'},
            4: {DESCR: 'No co-applicant'}
        }
    },
    'applicant_age': {
        DISP_NAME: 'Applicant Age',
        DESCR: 'The age, in years, of the applicant or borrower',
    },
    'applicant_age_above_62': {
        DISP_NAME: 'Applicant Age Above 62',
        DESCR: 'Whether the applicant or borrower age is above 62',
    },
    'co-applicant_age': {
        DISP_NAME: 'Co-Applicant Age',
        DESCR: 'The age, in years, of the first co-applicant or co-borrower',
    },
    'co-applicant_age_above_62': {
        DISP_NAME: 'Co-Applicant Age Above 62',
        DESCR: 'Whether the first co-applicant or co-borrower age is above 62',
    },
    'submission_of_application': {
        DISP_NAME: 'Submission of Application',
        DESCR: 'Whether the applicant or borrower submitted the '
               + 'application directly to the financial institution',
        CHOICES: {
            1: {DESCR: 'Submitted directly to your institution'},
            2: {DESCR: 'Not submitted directly to your institution'},
            3: {DESCR: 'Not applicable'},
            1111: {DESCR: 'Exempt'}
        }
    },
    'initially_payable_to_institution': {
        DISP_NAME: 'Initially Payable to Institution',
        DESCR: 'Whether the obligation arising from the covered loan was, '
               + 'or, in the case of an application, would have been, '
               + 'initially payable to the financial institution',
        CHOICES: {
            1: {DESCR: 'Initially payable to your institution'},
            2: {DESCR: 'Not initially payable to your institution'},
            3: {DESCR: 'Not applicable'},
            1111: {DESCR: 'Exempt'}
        }
    },
    'aus-1': {
        DISP_NAME: 'AUS Used 1',
        DESCR: 'The automated underwriting system(s) (AUS) used by '
               + 'the financial institution to evaluate the application',
        CHOICES: {
            1: {DESCR: 'Desktop Underwriter (DU)'},
            2: {DESCR: 'Loan Prospector (LP) or Loan Product Advisor'},
            3: {DESCR: 'Technology Open to Approved Lenders '
                       + '(TOTAL) Scorecard'},
            4: {DESCR: 'Guaranteed Underwriting System (GUS)'},
            5: {DESCR: 'Other'},
            6: {DESCR: 'Not applicable'},
            7: {DESCR: 'Internal Proprietary System'},
            1111: {DESCR: 'Exempt'}
        }
    },
    'aus-2': {
        DISP_NAME: 'AUS Used 2',
        DESCR: 'The automated underwriting system(s) (AUS) used by '
               + 'the financial institution to evaluate the application',
        CHOICES: {
            1: {DESCR: 'Desktop Underwriter (DU)'},
            2: {DESCR: 'Loan Prospector (LP) or Loan Product Advisor'},
            3: {DESCR: 'Technology Open to Approved Lenders '
                       + '(TOTAL) Scorecard'},
            4: {DESCR: 'Guaranteed Underwriting System (GUS)'},
            5: {DESCR: 'Other'},
            6: {DESCR: 'Not applicable'},
            7: {DESCR: 'Internal Proprietary System'},
            1111: {DESCR: 'Exempt'}
        }
    },
    AUS3: {
        DISP_NAME: 'AUS Used 3',
        DESCR: 'The automated underwriting system(s) (AUS) used '
               + 'by the financial institution to evaluate the application',
        CHOICES: {
            1: {DESCR: 'Desktop Underwriter (DU)'},
            2: {DESCR: 'Loan Prospector (LP) or Loan Product Advisor'},
            3: {DESCR: 'Technology Open to Approved Lenders '
                       + '(TOTAL) Scorecard'},
            4: {DESCR: 'Guaranteed Underwriting System (GUS)'},
            5: {DESCR: 'Other'},
            6: {DESCR: 'Not applicable'},
            7: {DESCR: 'Internal Proprietary System'},
            1111: {DESCR: 'Exempt'}
        }
    },
    AUS4: {
        DISP_NAME: 'AUS Used 4',
        DESCR: 'The automated underwriting system(s) (AUS) used by '
               + 'the financial institution to evaluate the application',
        CHOICES: {
            1: {DESCR: 'Desktop Underwriter (DU)'},
            2: {DESCR: 'Loan Prospector (LP) or Loan Product Advisor'},
            3: {DESCR: 'Technology Open to Approved Lenders '
                       + '(TOTAL) Scorecard'},
            4: {DESCR: 'Guaranteed Underwriting System (GUS)'},
            5: {DESCR: 'Other'},
            6: {DESCR: 'Not applicable'},
            7: {DESCR: 'Internal Proprietary System'},
            1111: {DESCR: 'Exempt'}
        }
    },
    AUS5: {
        DISP_NAME: 'AUS Used 5',
        DESCR: 'The automated underwriting system(s) (AUS) used by '
               + 'the financial institution to evaluate the application',
        CHOICES: {
            1: {DESCR: 'Desktop Underwriter (DU)'},
            2: {DESCR: 'Loan Prospector (LP) or Loan Product Advisor'},
            3: {DESCR: 'Technology Open to Approved Lenders '
                       + '(TOTAL) Scorecard'},
            4: {DESCR: 'Guaranteed Underwriting System (GUS)'},
            5: {DESCR: 'Other'},
            6: {DESCR: 'Not applicable'},
            7: {DESCR: 'Internal Proprietary System'},
            1111: {DESCR: 'Exempt'}
        }
    },
    DENIAL_REASON1: {
        DISP_NAME: 'Denial Reason 1',
        DESCR: 'The principal reason, or reasons, for denial',
        FLD_TYPE: INT,
        CHOICES: {
            1: {DESCR: DENIAL_DEBT_TO_INCOME},
            2: {DESCR: DENIAL_EMPLOYMENT},
            3: {DESCR: DENIAL_CREDIT},
            4: {DESCR: DENIAL_COLLATERAL},
            5: {DESCR: DENIAL_INSUFFICIENT_CASH},
            6: {DESCR: DENIAL_UNVERIFIABLE},
            7: {DESCR: DENIAL_INCOMPLETE},
            8: {DESCR: DENIAL_MORTGAGE_DENIED},
            9: {DESCR: DENIAL_OTHER},
            10: {DESCR: DENIAL_NA},
        },
        DB_NAME: 'denial_reason1',
    },
    DENIAL_REASON2: {
        DISP_NAME: 'Denial Reason 2',
        DESCR: 'The principal reason, or reasons, for denial',
        FLD_TYPE: INT,
        CHOICES: {
            1: {DESCR: DENIAL_DEBT_TO_INCOME},
            2: {DESCR: DENIAL_EMPLOYMENT},
            3: {DESCR: DENIAL_CREDIT},
            4: {DESCR: DENIAL_COLLATERAL},
            5: {DESCR: DENIAL_INSUFFICIENT_CASH},
            6: {DESCR: DENIAL_UNVERIFIABLE},
            7: {DESCR: DENIAL_INCOMPLETE},
            8: {DESCR: DENIAL_MORTGAGE_DENIED},
            9: {DESCR: DENIAL_OTHER},
            10: {DESCR: DENIAL_NA},
        },
        DB_NAME: 'denial_reason2',
    },
    DENIAL_REASON3: {
        DISP_NAME: 'Denial Reason 3',
        DESCR: 'The principal reason, or reasons, for denial',
        CHOICES: {
            1: {DESCR: 'Debt-to-income ratio'},
            2: {DESCR: 'Employment history'},
            3: {DESCR: 'Credit history'},
            4: {DESCR: 'Collateral'},
            5: {DESCR: 'Insufficient cash (downpayment, closing costs)'},
            6: {DESCR: 'Unverifiable information'},
            7: {DESCR: 'Credit application incomplete'},
            8: {DESCR: 'Mortgage insurance denied'},
            9: {DESCR: 'Other'},
            10: {DESCR: 'Not applicable'},
        }
    },
    DENIAL_REASON4: {
        DISP_NAME: 'Denial Reason 4',
        DESCR: 'The principal reason, or reasons, for denial',
        CHOICES: {
            1: {DESCR: 'Debt-to-income ratio'},
            2: {DESCR: 'Employment history'},
            3: {DESCR: 'Credit history'},
            4: {DESCR: 'Collateral'},
            5: {DESCR: 'Insufficient cash (downpayment, closing costs)'},
            6: {DESCR: 'Unverifiable information'},
            7: {DESCR: 'Credit application incomplete'},
            8: {DESCR: 'Mortgage insurance denied'},
            9: {DESCR: 'Other'},
            10: {DESCR: 'Not applicable'},
        }
    },
    TRACT_POP: {
        DISP_NAME: 'Tract Population',
        DESCR: 'Total population in tract'
    },
    TRACT_MIN_POP: {
        DISP_NAME: 'Tract Minority Population %',
        DESCR: 'Percentage of minority population to total '
               + 'population for tract, rounded to two decimal places'
    },
    MSA_MED_FAM_INC: {
        DISP_NAME: 'FFIEC Median Family Income for MSA/MD',
        DESCR: 'FFIEC Median family income in dollars for the MSA/MD '
               + 'in which the tract is located '
               + '(adjusted annually by FFIEC)'
    },
    TRACT_TO_INC: {
        DISP_NAME: 'Tract to MSA/MD Income %',
        DESCR: 'Percentage of tract median family income '
               + 'compared to MSA/MD median family income'
    },
    OWNER_UNITS: {
        DISP_NAME: 'Tract Owner Occupied Units',
        DESCR: 'Number of dwellings, including individual '
               + 'condominiums, that are lived in by the owner'
    },
    TRACT_FOUR_FAM: {
        DISP_NAME: 'Tract 1-4 Family Homes',
        DESCR: 'Dwellings that are built to house fewer than 5 families'
    },
    TRACT_MED_AGE: {
        DISP_NAME: 'Tract Median Age of Homes',
        DESCR: 'Tract median age of homes'
    }
}
