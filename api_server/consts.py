"""
consts.py: constants for the api_server package.
"""
import data.reports as rpts
import datasource.data_source as dsrc
import report.rpt_params as rparam

# We should (but don't completely at present!) put
# constants here that are shared across multiple API
# namespaces.
# Constants for one namespace should be in that namespace,
# and bubble up from there through apis/__init__.py to
# endpoints, if needed.
ACCESS_TOKEN = 'accessToken'
ADD = 'add'
AMI = 'AMI'
AMIS = 'Area Median Incomes'
AMI_FIELDS = 'AMI fields'
API_PRE = 'APIs'
AUTH_KEY = 'Auth-Key'
CENSUS_TRACTS = 'CensusTracts'
CHOICES = 'choices'
CONT_TYPE = 'Content-Type'
COUNTRIES = 'Countries'
CREATE = 'create'
CSV_REP = 'text/csv'
DATA = 'data'
DATE_RANGE_NM = "Date Range"
DELETE = 'delete'
FIELDS = 'fields'
FORM = 'form'
HMDA_ACCESS_TOKEN = 'EQwJ7Xu9qJAPFNJEdydATj32'
LIST = 'list'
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
SERVERS = 'Servers'
SERVERS_KEY = SERVERS
SIGNUP = 'signup'
STATES = 'States'
UNREGION = 'UNRegion'
UNREGIONS = 'UN Regions'
UNSUBREGION = 'UNSubRegion'
UNSUBREGIONS = 'UN SubRegions'
UNCOUNTRY = 'UNCountry'
UNCOUNTRIES = 'UN Countries'
USCNT = 'USCounty'
USCNTS = 'US Counties'
USDIVISION = 'USDivision'
USDIVISIONS = 'US Divisions'
USREGION = 'USRegion'
USREGIONS = 'US Regions'
USSTATE = 'USState'
USSTATES = 'US States'

USER = rpts.USER

# Endpoint categories:
ADD_API = 'AddDataSource'
API_DATA = 'APIData'
DMM_DATA = 'DMMData'
ENDPOINTS = 'Endpoints'
ENUMS = 'Enumerations'
GEO_DATA = 'GeoData'
HMDA_DATA = 'HMDAData'
INFRA_DATA = 'InfraData'
MENUS = 'Menus'
REPORT = 'Reports'
USER_DATA = 'UserData'
USER_PAY = 'UserPayments'

# from report parameters:
API_IDS = rparam.API_IDS
DATE_RANGE = rparam.DATE_RANGE
STYPES = rparam.STYPES

# types of HMDA data
AGGR = 'aggregate'
STATE = 'state'
