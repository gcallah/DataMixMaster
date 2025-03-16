"""
Endpoints for generative AI.
"""
from http import HTTPStatus

from flask import request
from flask_restx import Namespace, Resource, fields

import werkzeug.exceptions as wz

import genAI.gen_ai as gai

from api_server.consts import (
    CHAT,
    GEN_AI,
    GEN_AI_KEY,
)

DATA = 'Data'

api = Namespace(GEN_AI, 'Interacting with generative AI.')

gen_ai_fields = api.model('Prompt', {
    DATA: fields.Raw,
})


@api.route(f'/{CHAT}')
class GetAnalysis(Resource):
    """
    Get a map of our servers.
    """
    @api.expect(gen_ai_fields)
    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.BAD_REQUEST.value, 'Bad request')
    def post(self):
        prompt = 'Please write a research report on this JSON data.\n'
        data = request.json.get(DATA)
        if not data:
            raise wz.BadRequest('No data sent for analysis.')
        else:
            prompt += str(data)
        try:
            analysis = gai.get_analysis(prompt)
        except Exception as e:
            raise wz.BadRequest(f'Unable to generate an analysis: {str(e)}')
        return {GEN_AI_KEY: analysis}
