from flask_restx import Namespace, Resource

import ETL.dsrc_fields as dflds
import ETL.dsrc_form as dfrm

from api_server.consts import (
    DSRCS,
    FIELDS,
    FORM,
)

api = Namespace(DSRCS, 'Getting data about our data sources.')

SUBSET = 'subset'

DSRC_FIELDS = 'Data source fields'


@api.route(f'/{FIELDS}')
class DataSourceFields(Resource):
    """
    Get the data source fields.
    """
    def get(self):
        """
        Get the data source fields.
        """
        return {DSRC_FIELDS: dflds.get_flds()}


DSRC_FORM = 'Data source form'


@api.route(f'/{FORM}')
class DataSourceForm(Resource):
    """
    Get the data source search form.
    """
    def get(self):
        """
        Get the data source search form.
        """
        return {DSRC_FORM: dfrm.get_form()}
