"""
Endpoints describing our enumeration data types.
"""
from flask import request
from flask_restx import Namespace, Resource

import backendcore.api.common as acmn

import api_data.api_query as aqry
import api_data.cat_query as cqry
import api_data.factor_query as fqry

import data.domain as dom
import data.freq as frq

import datasource.missing_data as md
import datasource.primary_key as pk

from api_server.consts import (
    API_IDS,
    ENUMS,
    LIST,
    MAP,
    REFRESH,
    STYPES,
)

CATS = 'Categories'
DOMAINS = 'Domains'
FACTS = 'Factors'
KEY_TYPES = 'KeyTypes'
MDATA_EP = 'MissingData'

api = Namespace(ENUMS, 'Data about some enumerated types.')


@api.route(f'/{CATS}')
@api.route(f'/{CATS}/{MAP}')
class CatMap(Resource):
    """
    This endpoint returns all data source categories, mapped
    by cat_code.
    """
    def get(self):
        """
        Returns our data source categories as a dictionary.
        """
        return cqry.get_choices()


@api.route(f'/{CATS}/{LIST}')
class CatList(Resource):
    """
    This endpoint lists all data source categories.
    """
    def get(self):
        """
        Returns our data source categories as a list.
        """
        return {"Categories": cqry.fetch_list()}


@api.route(f'/{CATS}/{REFRESH}')
class CatRefresh(Resource):
    """
    This endpoint lists all data source categories.
    """
    def put(self):
        """
        Clears the category cache.
        The next access will re-populate it.
        """
        cqry.clear_cache()


@api.route(f'/{FACTS}/{MAP}')
class FactMap(Resource):
    """
    This endpoint returns all data source factors, mapped by code.
    """
    def get(self):
        """
        Returns our factors as a dictionary suitable for a dropdown.
        """
        return fqry.get_choices()


FACTORS = 'Factors'


@api.route(f'/{FACTS}/{LIST}')
class FactList(Resource):
    """
    This endpoint lists all data source factors.
    """
    def get(self):
        """
        Returns our data source factors as a list.
        """
        return {FACTORS: fqry.fetch_list()}


@api.route(f'/{STYPES}/{LIST}')
class Frequencies(Resource):
    """
    This endpoint lists all valid freqs: these are varieties of date
    series our system can handle.
    """
    def get(self):
        """
        Returns a list of valid frequencies.
        """
        return {"STypes": frq.get_valid_freqs()}


STYPE_MAP = "SType Map"


@api.route(f'/{STYPES}/{MAP}')
class FreqMap(Resource):
    """
    This endpoint maps valid frequencies to their meaning in English.
    We could add a `lang` param to get other languages.
    """
    @api.doc(params={API_IDS: 'Optional, comma sep. list of API IDs'})
    def get(self):
        """
        Returns a map of frequencies to their meaning.
        """
        choices = frq.get_choices().copy()
        args = acmn.get_args_from_req(request)
        if API_IDS in args:
            seen_freqs = []
            for dsrc_id in args[API_IDS].split(','):
                freq_id = aqry.get_ds_freq(dsrc_id)
                seen_freqs.append(freq_id)
            to_del = []
            for freq_id in choices:
                if freq_id not in seen_freqs:
                    to_del.append(freq_id)
            for freq_id in to_del:
                del choices[freq_id]
        return {STYPE_MAP: choices}


MISSING_DATA_MAP = 'Missing Data Map'


@api.route(f'/{MDATA_EP}/{MAP}')
class MissingDataMap(Resource):
    """
    This endpoint maps key types to their meaning in English.
    We could add a `lang` param to get other languages.
    """
    def get(self):
        """
        Returns a map of missing data handlers to their meaning.
        """
        return {MISSING_DATA_MAP: md.get_choices()}


KEYTYPE_MAP = 'KeyType Map'


@api.route(f'/{KEY_TYPES}/{MAP}')
class KeyTypeMap(Resource):
    """
    This endpoint maps key types to their meaning in English.
    We could add a `lang` param to get other languages.
    """
    def get(self):
        """
        Returns a map of key types to their meaning.
        """
        return {KEYTYPE_MAP: pk.get_key_type_map()}


@api.route(f'/{DOMAINS}/{LIST}')
class Domains(Resource):
    """
    This endpoint lists all valid domains: these are
    ways of interpolating and expanding data.
    """
    def get(self):
        """
        Returns a list of valid domains.
        """
        return {"Domains": dom.get_valid_domains()}
