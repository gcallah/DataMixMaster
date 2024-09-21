"""
We are cutting over from using `stype` to using `freq` to name our
frequency variables. This module still uses `stype` where the clients
depend upon that, but has cut over where they don't.
This module naturally will import from lots of places, but I do hope we can cut
back some of these imports!
"""
import os

from flask import Flask
from flask_cors import CORS
from flask_restx import Resource, Namespace
from werkzeug.routing import Rule

from backendcore.api.constants import (
    READ,
)

# We noqa this list because some of these constants are
# not used here, but forwarded to the tests.
from api_server.consts import (  # noqa F401
    ADD,
    ADD_API,
    AGGR,
    AMI,
    API_DATA,
    API_IDS,
    API_PRE,
    AUTH_KEY,
    BIBLIO,
    CAN_PROV,
    CAN_PROVS,
    CAN_REGION,
    CAN_REGIONS,
    CENSUS_TRACTS,
    CHAT,
    CHOICES,
    CREATE,
    CSV_REP,
    DATA,
    DATE_RANGE,
    DELETE,
    DMM_DATA,
    DSRCS,
    EDIT,
    ENDPOINTS,
    ENUMS,
    FIELDS,
    FORM,
    GEN_AI,
    GEO_DATA,
    GLOSSARY,
    GROSS_ISSUANCE,
    HMDA_ACCESS_TOKEN,
    HMDA_DATA,
    INFRA_DATA,
    IS_VALID,
    LIST,
    LOGIN,
    MAP,
    MENUS,
    MESSAGE,
    REPLACE,
    REPORT,
    RETRIEVE,
    SAVE,
    SEC_MANAGER,
    SEC_MANAGER_KEY,
    SEM_SRCH_APIS,
    SERVERS,
    SERVERS_KEY,
    SERVICER_PERF,
    SIGNUP,
    STATE,
    STYPES,
    UNCOUNTRIES,
    UNCOUNTRY,
    UNREGIONS,
    UNSUBREGION,
    UNSUBREGIONS,
    UPDATE,
    USCNT,
    USDIVISION,
    USDIVISIONS,
    USER,
    USER_DATA,
    USER_PAY,
    USREGION,
    USREGIONS,
    USSTATE,
    USSTATES,
)

import data.data_fmts as dfmt

from geo_data.un_region_consts import UN_REGION

import report.data_set as ds

from api_server.apis import (  # noqa F401
    api,
    signup,
    ACTION,
    AUTH_USERS,
    BALANCE,
    BIBLIO_FIELDS,
    BIBLIO_FORM,
    BIBLIO_MAP,
    CAN_PROV_FIELDS,
    CAN_PROV_FORM,
    CAN_REGION_FIELDS,
    CAN_REGION_FORM,
    CATS,
    CENSUS_TRACT_FIELDS,
    CENSUS_TRACT_FORM,
    COUNTRIES,
    CRT_INDICES,
    CRT_INDICES_FIELDS,
    DATE_RANGE_NM,
    DEBT,
    DELIQ,
    DSRC_FIELDS,
    DSRC_FORM,
    DOMAINS,
    EDITOR,
    EMAIL,
    FACTS,
    FACTORS,
    FIRST_NAME,
    GLOSSARY_FIELDS,
    GLOSSARY_FORM,
    GLOSSARY_MAP,
    IS_VALID_ED,
    JOURNAL,
    JOURNAL_TEXT_FIELDS,
    JOURNAL_TEXT_FORM,
    JOURNAL_TEXT_READ,
    JOURNAL_MANU_FIELDS,
    JOURNAL_MANU_CREATE_FORM,
    JOURNAL_MANU_READ,
    JOURNAL_MANU_COLUMNS_READ,
    JOURNAL_MANU_COLUMNS_ORDER,
    DASHCOLUMNS,
    KEY_TYPES,
    KEYTYPE_MAP,
    LAST_NAME,
    MANU,
    MASTHEAD,
    MDATA_EP,
    MISSING_DATA_MAP,
    MULTI_BALANCE,
    NEW_PW,
    ORG,
    PASSWORD,
    PEOPLE,
    PW_RESET_TOK,
    RECEIVE_ACTION,
    RECIP_EMAIL,
    RES_BALANCE,
    RESET_PW,
    RPT_DESTS,
    RPT_RECIPS,
    RPT_DEST_STR,
    RPT_ID,
    SAMPLE_PASSWORD,
    SAMPLE_SIGNUP_FLDS,
    STATE,
    STYPE_MAP,
    TEMPLATE,
    TEXT,
    USDIVISION_FIELDS,
    USREGION_FIELDS,
    USSTATE_FIELDS,
    USSTATE_YR,
    USSTATE_YR_FIELDS,
    USER_ID,
    VALID_KEY,
    YRLY_DEBT,
    YRLY_DELIQ,
)

app = Flask(__name__)
app.config['RESTX_ERROR_404_HELP'] = False
app.config['JSON_SORT_KEYS'] = False

CORS(app)
api.init_app(app)

DEF_PORT = 8000
LOCAL_HOST = '127.0.0.1'

PROJ_DIR = os.getenv('PROJ_DIR', default='')

REQ_API_FLDS = [ds.NAME, ds.DESCR, ds.DTYPE, ds.STYPE, ds.OUR_HDRS,
                ds.API_RESP_HDRS, ds.COLS, ds.DATA]

# Endpoint constants
ENDPOINT_STR = 'Available endpoints'

# new rule: the slashes (/) should NEVER be in constants
# unless the constant is a cat of two constants and needs the slash
# in between. The existing slashes will be eliminated CAUTIOUSLY.
APISEARCH = 'search'

HELLO = '/hello'
CHECKOUT_SESSION = f'/checkout_session/{CREATE}'
CUSTOMER_PORTAL = f'/customer_portal_session/{CREATE}'
FMT_DESCR = f'Valid formats: {dfmt.get_valid_fmts()}, default: json'

endpoints = Namespace(ENDPOINTS, 'Getting data about our endpoints.')
api.add_namespace(endpoints)

# Now add the namespace (NS) to the endpoints:
DMM_DATA_W_NS = f'{DMM_DATA}'

# User data
SIGNUP_W_NS = f'/{USER_DATA}/{SIGNUP}'
LOGIN_W_NS = f'/{USER_DATA}/{LOGIN}'
PW_RESET_TOK_W_NS = f'/{USER_DATA}/{PW_RESET_TOK}'
RESET_PW_W_NS = f'/{USER_DATA}/{RESET_PW}'
VALID_KEY_W_NS = f'/{USER_DATA}/{VALID_KEY}'
ADD_RECIP_W_NS = f'/{USER_DATA}/{RPT_RECIPS}/{ADD}'
REPLACE_RECIPS_W_NS = f'/{USER_DATA}/{RPT_RECIPS}/{REPLACE}'
LIST_RECIP_W_NS = f'/{USER_DATA}/{RPT_RECIPS}/{LIST}'

# Report
CREATE_RPT_W_NS = f'/{REPORT}/{CREATE}'
DELETE_RPT_W_NS = f'/{REPORT}/{DELETE}'
LIST_RPT_W_NS = f'/{REPORT}/{LIST}'
SAVE_RPT_W_NS = f'/{REPORT}/{SAVE}'
RETRIEVE_RPT_W_NS = f'/{REPORT}/{RETRIEVE}'
RPT_FORM_W_NS = f'/{REPORT}/{FORM}'
RPT_DESTS_W_NS = f'/{REPORT}/{RPT_DESTS}'
IS_VALID_ED_W_NS = f'/{REPORT}/{IS_VALID_ED}'

# Enums
CATS_W_NS = f'/{ENUMS}/{CATS}'
FACTS_W_NS = f'/{ENUMS}/{FACTS}'
MISSING_DATA_W_NS = f'/{ENUMS}/{MDATA_EP}'
KEY_TYPES_W_NS = f'/{ENUMS}/{KEY_TYPES}'
STYPES_W_NS = f'/{ENUMS}/{STYPES}'

# Infrastructure
SERVERS_W_NS = f'/{INFRA_DATA}/{SERVERS}'

# Journal
# text:
JTEXT_FIELDS_W_NS = f'/{JOURNAL}/{TEXT}/{FIELDS}'
JTEXT_FORM_W_NS = f'/{JOURNAL}/{TEXT}/{FORM}'
JTEXT_READ_W_NS = f'/{JOURNAL}/{TEXT}/{READ}'
JTEXT_UPDATE_W_NS = f'/{JOURNAL}/{TEXT}/{UPDATE}'
# manuscripts:
MANU_ACTION_READ_W_NS = f'/{JOURNAL}/{MANU}/{ACTION}/{READ}'
MANU_COLUMNS_READ_W_NS = f'/{JOURNAL}/{MANU}/{DASHCOLUMNS}/{READ}'
MANU_CREATE_FORM_W_NS = f'/{JOURNAL}/{MANU}/{CREATE}/{FORM}'
MANU_CREATE_W_NS = f'/{JOURNAL}/{MANU}/{CREATE}'
MANU_DELETE_W_NS = f'/{JOURNAL}/{MANU}/{DELETE}'
MANU_FETCH_STATE_W_NS = f'/{JOURNAL}/{MANU}/{STATE}/{RETRIEVE}'
MANU_FIELDS_W_NS = f'/{JOURNAL}/{MANU}/{FIELDS}'
MANU_READ_W_NS = f'/{JOURNAL}/{MANU}/{READ}'
MANU_RECEIVE_ACTION_W_NS = f'/{JOURNAL}/{MANU}/{RECEIVE_ACTION}'
MANU_STATES_READ_W_NS = f'/{JOURNAL}/{MANU}/{STATE}/{READ}'
MANU_UPDATE_W_NS = f'/{JOURNAL}/{MANU}/{UPDATE}'
# people:
PEOPLE_CREATE_FORM_W_NS = f'{JOURNAL}/{PEOPLE}/{CREATE}/{FORM}'
PEOPLE_CREATE_W_NS = f'{JOURNAL}/{PEOPLE}/{CREATE}'
PEOPLE_DELETE_W_NS = f'{JOURNAL}/{PEOPLE}/{DELETE}'
PEOPLE_FIELDS_W_NS = f'{JOURNAL}/{PEOPLE}/{FIELDS}'
PEOPLE_FORM_W_NS = f'{JOURNAL}/{PEOPLE}/{FORM}'
PEOPLE_MASTHEAD_W_NS = f'{JOURNAL}/{PEOPLE}/{MASTHEAD}'
PEOPLE_READ_W_NS = f'{JOURNAL}/{PEOPLE}/{READ}'
PEOPLE_UPDATE_W_NS = f'{JOURNAL}/{PEOPLE}/{UPDATE}'

# API data
DATE_RANGE_W_NS = f'/{API_DATA}/{DATE_RANGE}'

# Add API
ADD_API_W_NS = f'/{ADD_API}/{CREATE}'
ADD_API_FORM_W_NS = f'/{ADD_API}/{FORM}'
ADD_API_FORM_LIST_W_NS = f'/{ADD_API}/{FORM}/{LIST}'

# Data sources
DSRC_FIELDS_W_NS = f'/{DSRCS}/{FIELDS}'
DSRC_FORM_W_NS = f'/{DSRCS}/{FORM}'

# HMDA
HMDA_STATE_FORM_W_NS = f'/{HMDA_DATA}/{STATE}/{FORM}'
HMDA_STATE_LIST_W_NS = f'/{HMDA_DATA}/{STATE}/{LIST}'
HMDA_AGGR_FIELDS_W_NS = f'/{HMDA_DATA}/{AGGR}/{FIELDS}'
HMDA_AGGR_FORM_W_NS = f'/{HMDA_DATA}/{AGGR}/{FORM}'
HMDA_AGGR_LIST_W_NS = f'/{HMDA_DATA}/{AGGR}/{LIST}'
HMDA_AGGR_MAP_W_NS = f'/{HMDA_DATA}/{AGGR}/{MAP}'
HMDA_FIELDS_W_NS = f'/{HMDA_DATA}/{FIELDS}'

# DMM
AMI_FORM_W_NS = f'/{DMM_DATA}/{AMI}/{FORM}'
AMI_FIELDS_W_NS = f'/{DMM_DATA}/{AMI}/{FIELDS}'
AMI_LIST_W_NS = f'/{DMM_DATA}/{AMI}/{LIST}'
AMI_MAP_W_NS = f'/{DMM_DATA}/{AMI}/{MAP}'

# Generative AI
GEN_AI_CHAT_W_NS = f'/{GEN_AI}/{CHAT}'

# Geo data

# Canadian Provinces
CAN_PROV_FORM_W_NS = f'/{GEO_DATA}/{CAN_PROV}/{FORM}'
CAN_PROV_FIELDS_W_NS = f'/{GEO_DATA}/{CAN_PROV}/{FIELDS}'
CAN_PROV_MAP_W_NS = f'/{GEO_DATA}/{CAN_PROV}/{MAP}'

# Canadian Regions
CAN_REGION_FORM_W_NS = f'/{GEO_DATA}/{CAN_REGION}/{FORM}'
CAN_REGION_FIELDS_W_NS = f'/{GEO_DATA}/{CAN_REGION}/{FIELDS}'
CAN_REGION_MAP_W_NS = f'/{GEO_DATA}/{CAN_REGION}/{MAP}'

# US Census Tracts
CENSUS_TRACT_FIELDS_W_NS = f'/{GEO_DATA}/{CENSUS_TRACTS}/{FIELDS}'
CENSUS_TRACT_FORM_W_NS = f'/{GEO_DATA}/{CENSUS_TRACTS}/{FORM}'
CENSUS_TRACT_RETRIEVE_W_NS = f'/{GEO_DATA}/{CENSUS_TRACTS}/{RETRIEVE}'

# Countries
COUNTRY_CHOICES_W_NS = f'/{GEO_DATA}/{COUNTRIES}/{CHOICES}'
COUNTRY_FORM_W_NS = f'/{GEO_DATA}/{COUNTRIES}/{FORM}'
COUNTRY_FIELDS_W_NS = f'/{GEO_DATA}/{COUNTRIES}/{FIELDS}'
COUNTRY_MAP_W_NS = f'/{GEO_DATA}/{COUNTRIES}/{MAP}'

# US Counties
USCNT_RETRIEVE_W_NS = f'/{GEO_DATA}/{USCNT}/{RETRIEVE}'
USCNT_FORM_W_NS = f'/{GEO_DATA}/{USCNT}/{FORM}'
USCNT_FIELDS_W_NS = f'/{GEO_DATA}/{USCNT}/{FIELDS}'
USCNT_MAP_W_NS = f'/{GEO_DATA}/{USCNT}/{MAP}'

# US Divisions
USDIVISION_RETRIEVE_W_NS = f'/{GEO_DATA}/{USDIVISION}/{RETRIEVE}'
USDIVISION_FORM_W_NS = f'/{GEO_DATA}/{USDIVISION}/{FORM}'
USDIVISION_FIELDS_W_NS = f'/{GEO_DATA}/{USDIVISION}/{FIELDS}'
USDIVISION_MAP_W_NS = f'/{GEO_DATA}/{USDIVISION}/{MAP}'

# US Regions
USREGION_FORM_W_NS = f'/{GEO_DATA}/{USREGION}/{FORM}'
USREGION_FIELDS_W_NS = f'/{GEO_DATA}/{USREGION}/{FIELDS}'
USREGION_MAP_W_NS = f'/{GEO_DATA}/{USREGION}/{MAP}'

# US States
USSTATE_FORM_W_NS = f'/{GEO_DATA}/{USSTATE}/{FORM}'
USSTATE_FIELDS_W_NS = f'/{GEO_DATA}/{USSTATE}/{FIELDS}'
USSTATE_MAP_W_NS = f'/{GEO_DATA}/{USSTATE}/{MAP}'
USSTATE_CHOICES_W_NS = f'/{GEO_DATA}/{USSTATE}/{CHOICES}'
USSTATE_RETRIEVE_W_NS = f'/{GEO_DATA}/{USSTATE}/{RETRIEVE}'
STATE_YR = f'{GEO_DATA}/{USSTATE_YR}'
USSTATE_YR_FLDS_W_NS = f'/{STATE_YR}/{FIELDS}'
USSTATE_YR_DEBT_RPT_W_NS = f'/{STATE_YR}/{REPORT}/{DEBT}'
USSTATE_YR_YRLY_DEBT_RPT_W_NS = f'/{STATE_YR}/{REPORT}/{YRLY_DEBT}'
USSTATE_YR_DELIQ_RPT_W_NS = f'/{STATE_YR}/{REPORT}/{DELIQ}'
USSTATE_YR_YRLY_DELIQ_RPT_W_NS = f'/{STATE_YR}/{REPORT}/{YRLY_DELIQ}'
USSTATE_YR_BALANCE_RPT_W_NS = f'/{STATE_YR}/{REPORT}/{BALANCE}'
USSTATE_YR_RES_BALANCE_RPT_W_NS = f'/{STATE_YR}/{REPORT}/{RES_BALANCE}'
USSTATE_YR_MULTI_BALANCE_RPT_W_NS = f'/{STATE_YR}/{REPORT}/{MULTI_BALANCE}'

# UN Regions
UNREGION_FORM_W_NS = f'/{GEO_DATA}/{UN_REGION}/{FORM}'
UNREGION_FIELDS_W_NS = f'/{GEO_DATA}/{UN_REGION}/{FIELDS}'
UNREGION_MAP_W_NS = f'/{GEO_DATA}/{UN_REGION}/{MAP}'

# UN Subregions
UNSUBREGION_FORM_W_NS = f'/{GEO_DATA}/{UNSUBREGION}/{FORM}'
UNSUBREGION_FIELDS_W_NS = f'/{GEO_DATA}/{UNSUBREGION}/{FIELDS}'
UNSUBREGION_MAP_W_NS = f'/{GEO_DATA}/{UNSUBREGION}/{MAP}'
UNCOUNTRIES_FORM_W_NS = f'/{GEO_DATA}/{UNSUBREGION}/{FORM}'
UNCOUNTRIES_FIELDS_W_NS = f'/{GEO_DATA}/{UNCOUNTRY}/{FIELDS}'
UNCOUNTRIES_MAP_W_NS = f'/{GEO_DATA}/{UNCOUNTRY}/{MAP}'

# Glossary
GLOSSARY_ADD_FORM_W_NS = f'/{GLOSSARY}/{CREATE}/{FORM}'
GLOSSARY_ADD_W_NS = f'/{GLOSSARY}/{CREATE}'
GLOSSARY_DELETE_W_NS = f'/{GLOSSARY}/{DELETE}'
GLOSSARY_EDIT_W_NS = f'/{GLOSSARY}/{EDIT}'
GLOSSARY_FIELDS_W_NS = f'/{GLOSSARY}/{FIELDS}'
GLOSSARY_MAP_W_NS = f'/{GLOSSARY}/{MAP}'
GLOSSARY_FORM_W_NS = f'/{GLOSSARY}/{FORM}'

# Bibliography
BIBLIO_ADD_FORM_W_NS = f'/{BIBLIO}/{CREATE}/{FORM}'
BIBLIO_ADD_W_NS = f'/{BIBLIO}/{CREATE}'
BIBLIO_DELETE_W_NS = f'/{BIBLIO}/{DELETE}'
BIBLIO_EDIT_W_NS = f'/{BIBLIO}/{EDIT}'
BIBLIO_FIELDS_W_NS = f'/{BIBLIO}/{FIELDS}'
BIBLIO_FORM_W_NS = f'/{BIBLIO}/{FORM}'
BIBLIO_MAP_W_NS = f'/{BIBLIO}/{MAP}'

# CRTx Indices
CRT_INDICES_ADD_FORM_W_NS = f'/{CRT_INDICES}/{CREATE}/{FORM}'
CRT_INDICES_ADD_W_NS = f'/{CRT_INDICES}/{CREATE}'
CRT_INDICES_DELETE_W_NS = f'/{CRT_INDICES}/{DELETE}'
CRT_INDICES_EDIT_W_NS = f'/{CRT_INDICES}/{EDIT}'
CRT_INDICES_FIELDS_W_NS = f'/{CRT_INDICES}/{FIELDS}'
CRT_INDICES_FORM_W_NS = f'/{CRT_INDICES}/{FORM}'
CRT_INDICES_MAP_W_NS = f'/{CRT_INDICES}/{MAP}'

# Gross Issuance
GROSS_ISSUANCE_ADD_FORM_W_NS = f'/{GROSS_ISSUANCE}/{CREATE}/{FORM}'
GROSS_ISSUANCE_ADD_W_NS = f'/{GROSS_ISSUANCE}/{CREATE}'
GROSS_ISSUANCE_DELETE_W_NS = f'/{GROSS_ISSUANCE}/{DELETE}'
GROSS_ISSUANCE_EDIT_W_NS = f'/{GROSS_ISSUANCE}/{EDIT}'
GROSS_ISSUANCE_FIELDS_W_NS = f'/{GROSS_ISSUANCE}/{FIELDS}'
GROSS_ISSUANCE_FORM_W_NS = f'/{GROSS_ISSUANCE}/{FORM}'
GROSS_ISSUANCE_MAP_W_NS = f'/{GROSS_ISSUANCE}/{MAP}'

# Servicer Performance
SERVICER_PERF_ADD_FORM_W_NS = f'/{SERVICER_PERF}/{CREATE}/{FORM}'
SERVICER_PERF_ADD_W_NS = f'/{SERVICER_PERF}/{CREATE}'
SERVICER_PERF_DELETE_W_NS = f'/{SERVICER_PERF}/{DELETE}'
SERVICER_PERF_EDIT_W_NS = f'/{SERVICER_PERF}/{EDIT}'
SERVICER_PERF_FIELDS_W_NS = f'/{SERVICER_PERF}/{FIELDS}'
SERVICER_PERF_FORM_W_NS = f'/{SERVICER_PERF}/{FORM}'
SERVICER_PERF_MAP_W_NS = f'/{SERVICER_PERF}/{MAP}'

# Security Manager
SEC_MANAGER_RETRIEVE_W_NS = f'/{SEC_MANAGER}/{RETRIEVE}'
SEC_MANAGER_IS_VALID_W_NS = f'/{SEC_MANAGER}/{IS_VALID}'

# Template
TEMPLATE_ADD_FORM_W_NS = f'/{TEMPLATE}/{CREATE}/{FORM}'
TEMPLATE_ADD_W_NS = f'/{TEMPLATE}/{CREATE}'
TEMPLATE_DELETE_W_NS = f'/{TEMPLATE}/{DELETE}'
TEMPLATE_EDIT_W_NS = f'/{TEMPLATE}/{EDIT}'
TEMPLATE_FIELDS_W_NS = f'/{TEMPLATE}/{FIELDS}'
TEMPLATE_MAP_W_NS = f'/{TEMPLATE}/{MAP}'
TEMPLATE_FORM_W_NS = f'/{TEMPLATE}/{FORM}'


MENUS_W_NS = f'{MENUS}'

# For the frontend:
ENDPOINTS_MAP = {
    # These first two are being re-considered:
    'AMIFields': AMI_FIELDS_W_NS,
    'AMIForm': AMI_FORM_W_NS,
    'AMIList': AMI_LIST_W_NS,
    'AMIMap': AMI_MAP_W_NS,
    'APIs': f'/{API_DATA}',
    'AddAPI-form': ADD_API_FORM_W_NS,
    'AddAPI-form-list': ADD_API_FORM_LIST_W_NS,
    'AddRecip': ADD_RECIP_W_NS,
    'AuthKey': VALID_KEY_W_NS,
    'BibliographyAdd': BIBLIO_ADD_W_NS,
    'BibliographyAddForm': BIBLIO_ADD_FORM_W_NS,
    'BibliographyDelete': BIBLIO_DELETE_W_NS,
    'BibliographyFields': BIBLIO_FIELDS_W_NS,
    'BibliographyForm': BIBLIO_FORM_W_NS,
    'BibliographyMap': BIBLIO_MAP_W_NS,
    'BibliographyUpdate': BIBLIO_EDIT_W_NS,
    'CanProvinceFields': CAN_PROV_FIELDS_W_NS,
    'CanProvinceForm': CAN_PROV_FORM_W_NS,
    'CanProvinceMap': CAN_PROV_MAP_W_NS,
    'CanRegionFields': CAN_REGION_FIELDS_W_NS,
    'CanRegionForm': CAN_REGION_FORM_W_NS,
    'CanRegionMap': CAN_REGION_MAP_W_NS,
    'Categories': CATS_W_NS,
    'CensusTractFields': CENSUS_TRACT_FIELDS_W_NS,
    'CensusTractForm': CENSUS_TRACT_FORM_W_NS,
    'CensusTractRetrieve': CENSUS_TRACT_RETRIEVE_W_NS,
    'CountryChoices': COUNTRY_CHOICES_W_NS,
    'CountryFields': COUNTRY_FIELDS_W_NS,
    'CountryForm': COUNTRY_FORM_W_NS,
    'CountryMap': COUNTRY_MAP_W_NS,
    'CreateAPI': ADD_API_W_NS,
    'CreateReport': CREATE_RPT_W_NS,
    'DataSourceFields': DSRC_FIELDS_W_NS,
    'DataSourceForm': DSRC_FORM_W_NS,
    'DateRange': DATE_RANGE_W_NS,
    'DeleteReport': DELETE_RPT_W_NS,
    'Factors': FACTS_W_NS,
    'GenAIChat': GEN_AI_CHAT_W_NS,
    'GlossaryAdd': GLOSSARY_ADD_W_NS,
    'GlossaryAddForm': GLOSSARY_ADD_FORM_W_NS,
    'GlossaryDelete': GLOSSARY_DELETE_W_NS,
    'GlossaryFields': GLOSSARY_FIELDS_W_NS,
    'GlossaryForm': GLOSSARY_FORM_W_NS,
    'GlossaryQuery': GLOSSARY_MAP_W_NS,
    'GlossaryUpdate': GLOSSARY_EDIT_W_NS,
    'GrossIssuanceAdd': GROSS_ISSUANCE_ADD_W_NS,
    'GrossIssuanceAddForm': GROSS_ISSUANCE_ADD_FORM_W_NS,
    'GrossIssuanceDelete': GROSS_ISSUANCE_DELETE_W_NS,
    'GrossIssuanceFields': GROSS_ISSUANCE_FIELDS_W_NS,
    'GrossIssuanceForm': GROSS_ISSUANCE_FORM_W_NS,
    'GrossIssuanceMap': GROSS_ISSUANCE_MAP_W_NS,
    'GrossIssuanceUpdate': GROSS_ISSUANCE_EDIT_W_NS,
    'HMDAAggrFields': HMDA_AGGR_FIELDS_W_NS,
    'HMDAAggrForm': HMDA_AGGR_FORM_W_NS,
    'HMDAAggrQuery': HMDA_AGGR_LIST_W_NS,
    'HMDAAggrQueryMap': HMDA_AGGR_MAP_W_NS,
    'HMDAFieldsList': HMDA_FIELDS_W_NS,
    'HMDAStateForm': HMDA_STATE_FORM_W_NS,
    'HMDAStateQuery': HMDA_STATE_LIST_W_NS,
    'IsValidUser': SEC_MANAGER_IS_VALID_W_NS,
    'JournalManuscriptActionsRead': MANU_ACTION_READ_W_NS,
    'JournalManuscriptAdd': MANU_CREATE_W_NS,
    'JournalManuscriptAddForm': MANU_CREATE_FORM_W_NS,
    'JournalManuscriptColumnsRead': MANU_COLUMNS_READ_W_NS,
    'JournalManuscriptDelete': MANU_DELETE_W_NS,
    'JournalManuscriptFields': MANU_FIELDS_W_NS,
    'JournalManuscriptRead': MANU_READ_W_NS,
    'JournalManuscriptSendAction': MANU_RECEIVE_ACTION_W_NS,
    'JournalManuscriptStatesRead': MANU_STATES_READ_W_NS,
    'JournalManuscriptUpdate': MANU_UPDATE_W_NS,
    'JournalPeopleAdd': PEOPLE_CREATE_W_NS,
    'JournalPeopleAddForm': PEOPLE_CREATE_FORM_W_NS,
    'JournalPeopleDelete': PEOPLE_DELETE_W_NS,
    'JournalPeopleEdit': PEOPLE_UPDATE_W_NS,
    'JournalPeopleFields': PEOPLE_FIELDS_W_NS,
    'JournalPeopleForm': PEOPLE_FORM_W_NS,
    'JournalPeopleMasthead': PEOPLE_MASTHEAD_W_NS,
    'JournalPeopleRead': PEOPLE_READ_W_NS,
    'JournalTextFields': JTEXT_FIELDS_W_NS,
    'JournalTextForm': JTEXT_FORM_W_NS,
    'JournalTextMap': JTEXT_READ_W_NS,
    'JournalTextUpdate': JTEXT_UPDATE_W_NS,
    'ListRecips': LIST_RECIP_W_NS,
    'ListReports': LIST_RPT_W_NS,
    'Login': LOGIN_W_NS,
    'Menus': MENUS_W_NS,
    'MissingData': f'{MISSING_DATA_W_NS}/{MAP}',
    'QueryForm': '/query/form',
    'ReplaceRecip': REPLACE_RECIPS_W_NS,
    'ReportForm': RPT_FORM_W_NS,
    'ResetPW': RESET_PW_W_NS,
    'ResetTok': PW_RESET_TOK_W_NS,
    'RetrieveReport': RETRIEVE_RPT_W_NS,
    'RptDests': f'{RPT_DESTS_W_NS}/{LIST}',
    'RptDestsAuthList': f'{RPT_DESTS_W_NS}/{AUTH_USERS}/{LIST}',
    'STypes': f'{STYPES_W_NS}/{MAP}',
    'SaveReport': SAVE_RPT_W_NS,
    'Search': f'/{APISEARCH}',
    'SecurityManager': SEC_MANAGER_RETRIEVE_W_NS,
    'ServerMap': f'{SERVERS_W_NS}/{MAP}',
    'ServicerPerfomanceAdd': SERVICER_PERF_ADD_W_NS,
    'ServicerPerfomanceAddForm': SERVICER_PERF_ADD_FORM_W_NS,
    'ServicerPerfomanceDelete': SERVICER_PERF_DELETE_W_NS,
    'ServicerPerfomanceFields': SERVICER_PERF_FIELDS_W_NS,
    'ServicerPerfomanceForm': SERVICER_PERF_FORM_W_NS,
    'ServicerPerfomanceMap': SERVICER_PERF_MAP_W_NS,
    'ServicerPerfomanceUpdate': SERVICER_PERF_EDIT_W_NS,
    'Signup': SIGNUP_W_NS,
    'UNCountriesFields': UNCOUNTRIES_FIELDS_W_NS,
    'UNCountriesForm': UNCOUNTRIES_FORM_W_NS,
    'UNCountriesMap': UNCOUNTRIES_MAP_W_NS,
    'UNRegionFields': UNREGION_FIELDS_W_NS,
    'UNRegionForm': UNREGION_FORM_W_NS,
    'UNRegionMap': UNREGION_MAP_W_NS,
    'UNSubRegionFields': UNSUBREGION_FIELDS_W_NS,
    'UNSubRegionForm': UNSUBREGION_FORM_W_NS,
    'UNSubRegionMap': UNSUBREGION_MAP_W_NS,
    'USCountyFields': USCNT_FIELDS_W_NS,
    'USCountyForm': USCNT_FORM_W_NS,
    'USCountyMap': USCNT_MAP_W_NS,
    'USCountyRetrieve': USCNT_RETRIEVE_W_NS,
    'USDivisionFields': USDIVISION_FIELDS_W_NS,
    'USDivisionForm': USDIVISION_FORM_W_NS,
    'USDivisionMap': USDIVISION_MAP_W_NS,
    'USDivisionRetrieve': USDIVISION_RETRIEVE_W_NS,
    'USRegionFields': USREGION_FIELDS_W_NS,
    'USRegionForm': USREGION_FORM_W_NS,
    'USRegionMap': USREGION_MAP_W_NS,
    'USStateBalanceReport': USSTATE_YR_BALANCE_RPT_W_NS,
    'USStateChoices': USSTATE_CHOICES_W_NS,
    'USStateDebtReport': USSTATE_YR_DEBT_RPT_W_NS,
    'USStateDeliqReport': USSTATE_YR_DELIQ_RPT_W_NS,
    'USStateFields': USSTATE_FIELDS_W_NS,
    'USStateForm': USSTATE_FORM_W_NS,
    'USStateMap': USSTATE_MAP_W_NS,
    'USStateMultiBalanceReport': USSTATE_YR_MULTI_BALANCE_RPT_W_NS,
    'USStateResBalanceReport': USSTATE_YR_RES_BALANCE_RPT_W_NS,
    'USStateRetrieve': USSTATE_RETRIEVE_W_NS,
    'USStateYearlyDebtReport': USSTATE_YR_YRLY_DEBT_RPT_W_NS,
    'USStateYearlyDeliq': USSTATE_YR_YRLY_DELIQ_RPT_W_NS,
    'USStateYearlyFields': USSTATE_YR_FLDS_W_NS,
    'ValidEditor': IS_VALID_ED_W_NS,
}

# The following is for our tests... don't put an endpoint
# in here if you don't mean to test it:
VALID_ENDPOINTS = [SIGNUP_W_NS, LOGIN_W_NS, CREATE_RPT_W_NS, HELLO,
                   CATS_W_NS, f'{STYPES_W_NS}/{LIST}']

SUCCESS = 0


@api.route(HELLO)
class Hello(Resource):
    """
    A simple endpoint to ping and see if the server is running.
    """
    def get(self):
        """
        Responds with {MESSAGE: "Hello, World!"}
        """
        return {MESSAGE: "Hello, World!"}

    def post(self):
        """
        Just testing having post and get in the same class.
        """
        return {MESSAGE: "Hello, World!"}


EP_MAP_KEY = 'Endpoint Map'


@endpoints.route(f'/{MAP}')
class EndpointsMap(Resource):
    """
    A mapping of names to endpoints for the front end.
    """
    def get(self):
        """
        Returns a map of meaningful names for endpoints to URLs.
        """
        return {EP_MAP_KEY: ENDPOINTS_MAP}


@endpoints.route(f'/{LIST}')
class Endpoints(Resource):
    """
    This endpoint lists all of our endpoints.
    For this endpoint only, it is OK to have lots of code in here, since
    this endpoint deals with endpoints.
    """
    def get(self):
        """
        List our endpoints and their documentation.
        """
        invalid_rules = [
            "/",
            "/swagger.json",
            "/swaggerui/<path:filename>",
            "/static/<path:filename>"
        ]

        rules = list(rule for rule in app.url_map.iter_rules())
        rules = filter(lambda r: r.rule not in invalid_rules, rules)

        endpoints = dict()
        for rule in rules:
            endpoints[rule.rule] = self._rule_docs(rule)

        return {ENDPOINT_STR: endpoints}

    @staticmethod
    def _rule_docs(rule: Rule):
        """
        For the given rule, assemble all supported HTTP methods and their
        documentation.
        """
        rule_class = app.view_functions[rule.endpoint].view_class
        methods = list(app.view_functions[rule.endpoint].methods)
        methods = map(lambda x: x.lower(), methods)

        method_dict = {}
        for m in methods:
            rule_func = getattr(rule_class, m)
            doc = rule_func.__doc__.strip() if rule_func.__doc__ else None
            method_dict[m] = doc

        return method_dict


if __name__ == "__main__":
    print("You should use local.sh or all_local.sh to run the server.")
