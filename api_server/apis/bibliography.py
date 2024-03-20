"""
Glossary endpoints.
"""
from http import HTTPStatus

from flask import request

from flask_restx import Namespace, Resource

from api_server.consts import (
    BIBLIO, FORM, FIELDS, MAP,
)

import common.api_common as acmn

import bibliography.fields as flds
import bibliography.form as form
import bibliography.query as qry

api = Namespace(BIBLIO, 'Stored bibliography.')


BIBLIO_FORM = 'Bibliography Form'


@api.route(f'/{FORM}')
class BibliographyForm(Resource):
    """
    Returns the bibliography form.
    """
    def get(self):
        """
        Returns the bibliography form.
        """
        return {BIBLIO_FORM: form.get_form()}


BIBLIO_FIELDS = 'Bibliography Fields'


@api.route(f'/{FIELDS}')
class BibliographyFields(Resource):
    """
    Returns the bibliography fields.
    """
    def get(self):
        """
        Returns the bibliography fields.
        """
        return {BIBLIO_FIELDS: flds.get_flds()}


BIBLIO_MAP = 'Bibliography Map'


@api.route(f'/{MAP}')
class BibliographyMap(Resource):
    """
    Returns all bibliography entries in a dictionary
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Not Found')
    @api.doc(params=form.get_form_descr())
    def get(self):
        args = acmn.get_args_from_req(request)
        authors = args.get(flds.AUTHORS)
        keywords = args.get(flds.KEYWORDS)
        title = args.get(flds.TITLE)
        data = {}
        if authors or keywords or title:
            data = qry.search_by_authors_keywords_title(authors,
                                                        keywords,
                                                        title)
        else:
            data = qry.fetch_dict()
        return {BIBLIO_MAP: qry.format_for_disp(data)}


"""
@api.route(f'/{ADD}')
class BibliographyAdd(Resource):
    Adds a single bibliographical entry
    def get(self):
        Adds a single bibliographical entry
        return {BIBLIO_MAP: {'entry 1': 'temp'}}
"""
