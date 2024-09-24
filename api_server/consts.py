"""
consts.py: constants for the api_server package.
"""
from backendcore.common.constants import EMAIL  # noqa F401
from common.constants import CODE  # noqa F401
from common.api_consts import AUTH_KEY  # noqa F401

from data.rpt_query import USER  # noqa F401

import datasource.data_source as dsrc

from report.rpt_form import (  # noqa F401
    API_IDS,
    DATE_RANGE,
    STYPES,
)

# We should (but don't completely at present!) put
# constants here that are shared across multiple API
# namespaces.
# Constants for one namespace should be in that namespace,
# and bubble up from there through apis/__init__.py to
# endpoints, if needed.
ACCESS_TOKEN = 'accessToken'
ACCESS = 'access'
ADD = 'add'
AMI = 'AMI'
AMIS = 'Area Median Incomes'
AMI_FIELDS = 'AMI fields'
API_PRE = 'APIs'
CAN_PROV = 'CanProvinces'
CAN_PROVS = 'Canadian Provinces'
CAN_REGION = 'CanRegions'
CAN_REGIONS = 'Canadian Regions'
CENSUS_TRACTS = 'CensusTracts'
CHAT = 'chat'
CHOICES = 'choices'
CONT_TYPE = 'Content-Type'
COUNTRIES = 'Countries'
CREATE = 'create'
CSV_REP = 'text/csv'
DATA = 'data'
DELETE = 'delete'
EDIT = 'edit'
ERROR = 'error'
FIELDS = 'fields'
FORM = 'form'
HMDA_ACCESS_TOKEN = 'EQwJ7Xu9qJAPFNJEdydATj32'
GEN_AI = 'genAI'
GEN_AI_KEY = 'Analysis'
IS_VALID = 'isValid'
JOURNAL = 'Journal'
LIST = 'list'
LOG = 'log'
LOGIN = 'login'
MAP = 'map'
MESSAGE = 'message'
MSA = 'MSA'
MSAS = 'MSAs'
PASS_PHRASE = dsrc.PASS_PHRASE
REFRESH = 'refresh'
REPLACE = 'replace'
RETRIEVE = 'retrieve'
REQ_ORIGIN = 'Origin'
SAVE = 'save'
SEC_MANAGER = 'SecurityManager'
SEC_MANAGER_KEY = 'Security Manager'
SEM_SRCH_APIS = 'SemanticSearchAPIs'
SERVER = 'server'
SERVERS = 'Servers'
SERVERS_KEY = SERVERS
SIGNUP = 'signup'
STATES = 'States'
UNREGIONS = 'UN Regions'
UNSUBREGION = 'UNSubRegion'
UNSUBREGIONS = 'UN SubRegions'
UNCOUNTRY = 'UNCountry'
UNCOUNTRIES = 'UN Countries'
UPDATE = 'update'
USCNT = 'USCounty'
USCNTS = 'US Counties'
USDIVISION = 'USDivision'
USDIVISIONS = 'US Divisions'
USER_ID = 'user_id'
USREGION = 'USRegion'
USREGIONS = 'US Regions'
USSTATE = 'USState'
USSTATES = 'US States'

# Endpoint categories:
ADD_API = 'AddDataSource'
API_DATA = 'APIData'
BIBLIO = 'Bibliography'
DMM_DATA = 'DMMData'
DSRCS = 'DataSources'
ENDPOINTS = 'Endpoints'
ENUMS = 'Enumerations'
GEO_DATA = 'GeoData'
HMDA_DATA = 'HMDAData'
INFRA_DATA = 'InfraData'
MENUS = 'Menus'
REPORT = 'Reports'
USER_DATA = 'UserData'
USER_PAY = 'UserPayments'
GLOSSARY = 'Glossary'
GROSS_ISSUANCE = 'GrossIssuance'
SERVICER_PERF = 'ServicerPerformance'

# types of HMDA data
AGGR = 'aggregate'
STATE = 'state'
