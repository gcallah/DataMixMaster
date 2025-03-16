"""
Endpoints describing our infrastructure.
"""
from flask import request
from flask_restx import Namespace, Resource
from http import HTTPStatus
import requests.exceptions as reqe
import werkzeug.exceptions as wz

import backendcore.api.common as acmn

from common.constants import START_DATE, END_DATE

import api_data.utils.api_summary as apisum
import api_data.api_query as aqry


from api_server.consts import (
    API_DATA,
    API_IDS,
    API_PRE,
    DATA,
    DATE_RANGE,
    LIST,
)

api = Namespace(API_DATA, 'Getting data about our stored APIs.')

CAT = 'cat'
DATE_RANGE_NM = "Date Range"
SUBSET = 'subset'
NUM_RESULTS = 'Number of Results'


@api.route('')
class APIs(Resource):
    """
    This endpoint lists all available external APIs.
    """
    @api.doc(params={
        NUM_RESULTS: "If None, return all APIs. Mainly used for swagger.",
    })
    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.NOT_FOUND.value, 'Not Found')
    def get(self):
        """
        Responds with a full listing of all active APIs, or
        or limited by Number of Results.
        """
        args = acmn.get_args_from_req(request)
        limit = args.get(NUM_RESULTS)
        dsrc = aqry.fetch_short_dict()
        if limit:
            return {k: dsrc[k] for k in list(dsrc)[:int(limit)]}
        else:
            return dsrc


@api.route(f'/{LIST}')
class APISummary(Resource):
    """
    This endpoint summarizes all available external APIs.
    """
    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.NOT_FOUND.value, 'Not Found')
    def get(self):
        """
        Responds with summary information on all APIs.
        """
        return {API_PRE: apisum.get_summary()}


@api.route('/<api_id>')
class APIInfo(Resource):
    """
    Fetch our info about a data source.
    """
    def get(self, api_id):
        """
        Fetch our info about a data source.
        """
        data_src_json = aqry.fetch_by_key(api_id)
        if data_src_json:
            return {"API info": data_src_json}
        else:
            raise wz.NotFound(f'No data source with {api_id=}')


@api.route(f'/{DATE_RANGE}')
class APIDates(Resource):
    """
    Find out start and end dates for a set of APIs.
    """
    @api.doc(params={API_IDS: 'Comma separated list of data source IDs'})
    def get(self):
        """
        Return start and end dates for a set of APIs.
        A return a `None` means "use all dates."
        """
        args = acmn.get_args_from_req(request)
        earliest_start = None
        latest_end = None
        dsrc_ids = args[API_IDS]
        if not dsrc_ids:
            raise wz.BadRequest('No API IDs in date range request.')
        for dsrc_id in dsrc_ids.split(','):
            start_date = aqry.get_ds_start_date(dsrc_id)
            if start_date is None:
                continue
            if earliest_start is None or start_date < earliest_start:
                earliest_start = start_date
            end_date = aqry.get_ds_end_date(dsrc_id)
            if end_date is None:
                continue
            if latest_end is None or end_date > latest_end:
                latest_end = end_date
        return {DATE_RANGE_NM:
                {START_DATE: earliest_start,
                 END_DATE: latest_end}}


@api.route(f'/{DATA}/<api_id>')
class APIData(Resource):
    """
    Fetch data from an API with no processing.
    """
    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.BAD_REQUEST.value, 'Bad Request')
    def get(self, api_id):
        """
        Fetches data from api_id with no processing.
        """
        try:
            data = aqry.get_data_source_data(api_id)
            if not data:
                raise wz.NotFound(f'No data for {api_id=}')
        except reqe.RequestException as e:
            e = e.response
            raise wz.BadRequest("An error occured when fetching the data: "
                                f"{e.status_code} {e.reason}")
        url = aqry.get_data_source_url(api_id)
        return {"URL": url,
                "API data": data}

# Commenting this out for now, but I'll delete it when I
# copy it into the new flask server. -Boaz 5.11.24
# @api.route(f'/{SEM_SRCH_APIS}/<query>')
# class APISemSearch(Resource):
#     """
#     Fetches APIs semantically related to a given search string
#     """

#     default_limit = 50

#     @api.doc(params={
#         NUM_RESULTS: f"If none, return the best {default_limit} APIs"
#     })
#     def get(self, query):
#         """
#         Fetches APIs semantically related to a given search string
#         """
#         args = acmn.get_args_from_req(request)
#         limit = int(args.get(NUM_RESULTS))
#         fields_to_remove = ['_id', 'name_embedding', 'descr_embedding',]

#         if not limit:
#             limit = self.default_limit
#         index = 'API_vector_index'
#         key = 'name_embedding'
#         numCandidates = 5000
#         results = avsrch.queryAPIVectorSearch(
#             index,
#             key,
#             query,
#             numCandidates,
#             limit
#             )
#         results_list = list(results)
#         for item in results_list:
#             for field in fields_to_remove:
#                 try:
#                     if item[field]:
#                         del item[field]
#                 except Exception as inst:
#                     print(inst)
#         return results_list
