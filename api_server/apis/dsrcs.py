from http import HTTPStatus

from flask import request
from flask_restx import Namespace, Resource

import common.api_common as acmn

import ETL.dsrc_fields as dflds
import ETL.dsrc_form as dfrm
import ETL.dsrc_query as dqry

from api_server.consts import (
    DSRCS,
    FIELDS,
    FORM,
    LIST,
)

api = Namespace(DSRCS, 'Getting data about our data sources.')

SUBSET = 'subset'


@api.route(f'/{LIST}')
class DataSources(Resource):
    """
    This endpoint lists all available data sources.
    If `subset` is present get data sources for that subset.
    """
    @api.doc(params={
        SUBSET: "If not None, get data sources belonging to just this subset.",
    })
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Not Found')
    def get(self):
        """
        Responds with a full listing of all active data sources, or
        or filtered by `SUBSET` if present.
        """
        args = acmn.get_args_from_req(request)
        return dqry.fetch_dict(subset=args.get(SUBSET))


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
