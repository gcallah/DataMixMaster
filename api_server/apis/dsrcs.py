from flask_restx import Namespace, Resource

import api_data.api_fields as aflds
import api_data.api_form as afrm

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
        return {DSRC_FIELDS: aflds.get_flds()}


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
        return {DSRC_FORM: afrm.get_form()}
