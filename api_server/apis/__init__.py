"""
Aggregate all of the api namespaces.
"""
from flask_restx import Api

from api_server.consts import AUTH_KEY

from journal_api.journal import api as sf_journal
from journal_api.journal import (  # noqa F401
    ACTION,
    ADD_FILE,
    DASHCOLUMNS,
    EDITOR,
    FILE,
    JOURNAL,
    JOURNAL_MANU_COLUMNS_READ,
    JOURNAL_MANU_COLUMNS_ORDER,
    JOURNAL_MANU_CREATE_FORM,
    JOURNAL_MANU_FIELDS,
    JOURNAL_MANU_READ,
    JOURNAL_TEXT_FIELDS,
    JOURNAL_TEXT_FORM,
    JOURNAL_TEXT_READ,
    MANU,
    MASTHEAD,
    PEOPLE,
    PEOPLE_FIELDS,
    RECEIVE_ACTION,
    STATE,
    TEXT,

)

from api_server.apis.add_api import api as add_api
from api_server.apis.api_data import api as api_data
from api_server.apis.bibliography import api as bibliography
from api_server.apis.dmm_data import api as dmm_data
from api_server.apis.dsrcs import api as dsrcs
from api_server.apis.enums import api as enums
from api_server.apis.sfa_fontinilla import api as crt_indexes
from api_server.apis.sfa_servicer_perf import api as servicer_perf
from api_server.apis.sfa_gross_issuance import api as gross_issuance
# had to change module name (no _) for tests to work:
from api_server.apis.geodata import api as geo_data
from api_server.apis.glossary import api as glossary
# had to change module name for tests to work:
from api_server.apis.hmda_data import api as hmda_data
from api_server.apis.infra import api as infra
from api_server.apis.menus import api as menu_data
from api_server.apis.report import api as report
from api_server.apis.sec_manager import api as sec_manager
from api_server.apis.templates import api as templates
from api_server.apis.user_data import api as user_data
from api_server.apis.user_pay import api as user_pay

from api_server.apis.api_data import (  # noqa F401
    DATE_RANGE_NM,
)

from api_server.apis.bibliography import ( # noqa F401
    BIBLIO_FIELDS,
    BIBLIO_FORM,
    BIBLIO_MAP,
)

from api_server.apis.dsrcs import (  # noqa F401
    DSRC_FIELDS,
    DSRC_FORM,
)

from api_server.apis.enums import (  # noqa F401
    CATS,
    DOMAINS,
    FACTS,
    FACTORS,
    KEY_TYPES,
    KEYTYPE_MAP,
    MDATA_EP,
    MISSING_DATA_MAP,
    STYPE_MAP,
)

from api_server.apis.geodata import (  # noqa F401
    BALANCE,
    CAN_PROV_FIELDS,
    CAN_PROV_FORM,
    CAN_REGION_FIELDS,
    CAN_REGION_FORM,
    COUNTRIES,
    CENSUS_TRACT_FIELDS,
    CENSUS_TRACT_FORM,
    DEBT,
    DELIQ,
    MULTI_BALANCE,
    RES_BALANCE,
    USDIVISION_FIELDS,
    USREGION_FIELDS,
    USSTATE_FIELDS,
    USSTATE_YR,
    USSTATE_YR_FIELDS,
    YRLY_DEBT,
    YRLY_DELIQ,
)

from api_server.apis.glossary import (  # noqa F401
    GLOSSARY_FIELDS,
    GLOSSARY_FORM,
    GLOSSARY_MAP,
)

from api_server.apis.report import (  # noqa F401
    AUTH_USERS,
    IS_VALID_ED,
    RPT_DESTS,
    RPT_DEST_STR,
    RPT_ID,
)

from api_server.apis.sfa_fontinilla import (  # noqa F401
    CRT_INDICES,
    CRT_INDICES_FIELDS,
    TIME_SERIES,
)

from api_server.apis.sfa_servicer_perf import (  # noqa F401
    SERVICER_PERF_FIELDS,
    SERVICER_PERF_FORM,
    SERVICER_PERFS,
)

from api_server.apis.sfa_gross_issuance import (  # noqa F401
    GROSS_ISSUANCE_FIELDS,
    GROSS_ISSUANCE_FORM,
    GROSS_ISSUANCES,
)

from api_server.apis.templates import (  # noqa F401
    TEMPLATE,
    TEMPLATES,
    TEMPLATE_FIELDS,
    TEMPLATE_FORM,
)

from api_server.apis.user_data import (  # noqa F401
    signup,
    EMAIL,
    FIRST_NAME,
    LAST_NAME,
    NEW_PW,
    NEW_RECIPS_KEY,
    ORG,
    PASSWORD,
    PW_RESET_TOK,
    RECIP_EMAIL,
    RESET_PW,
    RPT_RECIPS,
    SAMPLE_PASSWORD,
    SAMPLE_SIGNUP_FLDS,
    USER_ID,
    VALID_KEY,
)

SWAG_AUTH_TYPE_FIELD = 'type'
SWAG_AUTH_TYPE = 'apiKey'
SWAG_AUTH_LOC_FIELD = 'in'
SWAG_AUTH_LOC = 'in'
SWAG_AUTH_NM_FIELD = 'name'
authorizations = {
    AUTH_KEY: {
        SWAG_AUTH_TYPE_FIELD: SWAG_AUTH_TYPE,
        SWAG_AUTH_LOC_FIELD: SWAG_AUTH_LOC,
        SWAG_AUTH_NM_FIELD: AUTH_KEY
    }
}

api = Api(
    title='DataMixMaster API Server',
    version='1.0',
    description='A service for aggregating data sources.',
    contact={
        'email': 'gcallah@mac.com',
        'name': 'Gene Callahan',
    },
    authorizations=authorizations,
)

api.add_namespace(add_api)
api.add_namespace(api_data)
api.add_namespace(bibliography)
api.add_namespace(crt_indexes)
api.add_namespace(dmm_data)
api.add_namespace(dsrcs)
api.add_namespace(enums)
api.add_namespace(geo_data)
api.add_namespace(glossary)
api.add_namespace(gross_issuance)
api.add_namespace(hmda_data)
api.add_namespace(infra)
api.add_namespace(menu_data)
api.add_namespace(report)
api.add_namespace(sec_manager)
api.add_namespace(servicer_perf)
api.add_namespace(sf_journal)
api.add_namespace(templates)
api.add_namespace(user_data)
api.add_namespace(user_pay)


def get_api_obj():
    return api
