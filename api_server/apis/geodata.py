"""
Geographical endpoints.
"""
from http import HTTPStatus

from flask import request

from flask_restx import Namespace, Resource

import werkzeug.exceptions as wz

import backendcore.api.common as acmn

from backendcore.data.fields import ORIGIN
from common.api_consts import TITLE

import geo_data.geo_entities as gent

import geo_data.can_region_fields as crflds
import geo_data.can_region_form as crform
import geo_data.can_region_query as crqry

import geo_data.can_prov_fields as cpflds
import geo_data.can_prov_form as cpform
import geo_data.can_prov_query as cpqry

import geo_data.census_tract_fields as ctflds
import geo_data.census_tract_form as ctform
import geo_data.census_tract_query as ctqry

import geo_data.county_fields as cntflds
import geo_data.county_form as cntform
import geo_data.county_query as cntqry

import geo_data.country_fields as ctrflds
import geo_data.country_form as ctrform
import geo_data.country_query as ctrqry

import geo_data.division_fields as divflds
import geo_data.division_form as divform
import geo_data.division_query as divqry

import geo_data.msa_fields as msaflds
import geo_data.msa_form as msaform
import geo_data.msa_query as msaqry

import geo_data.region_fields as regflds
import geo_data.region_form as regform
import geo_data.region_query as regqry

import geo_data.state_fields as staflds
import geo_data.state_form as staform
import geo_data.state_query as staqry

import geo_data.state_yearly_fields as syflds
import geo_data.state_yearly_query as syqry

import geo_data.un_region_fields as unregflds
import geo_data.un_region_form as unregform
import geo_data.un_region_query as unregqry
from geo_data.un_region_consts import UN_REGION

import geo_data.un_subregion_fields as unsregflds
import geo_data.un_subregion_form as unsregform
import geo_data.un_subregion_query as unsregqry

from api_server.consts import (
    CAN_PROV,
    CAN_PROVS,
    CAN_REGION,
    CAN_REGIONS,
    CENSUS_TRACTS,
    CHOICES,
    COUNTRIES,
    FIELDS,
    FORM,
    GEO_DATA,
    MAP,
    MSA,
    MSAS,
    REQ_ORIGIN,
    REPORT,
    RETRIEVE,
    UNREGIONS,
    UNSUBREGION,
    UNSUBREGIONS,
    USCNT,
    USCNTS,
    USDIVISION,
    USDIVISIONS,
    USREGION,
    USREGIONS,
    USSTATE,
    USSTATES,
)

MBS = 'MBS'
UNPAID = 'Unpaid Principal Balance'
DEBT_TITLE = 'Debt per Household'
DELIQ_TITLE = 'Delinquency per Household'
RES_BAL_TITLE = f'Residential {MBS} ({UNPAID})'
MULTI_BAL_TITLE = f'Multi-Family {MBS} ({UNPAID})'
USSTATE_YR = 'USStateYearly'
DEBT = 'debt'
YRLY_DEBT = 'yrly_debt'
DELIQ = 'deliq'
YRLY_DELIQ = 'yrly_deliq'
BALANCE = 'balance'
RES_BALANCE = 'res_balance'
MULTI_BALANCE = 'multi_balance'

api = Namespace(GEO_DATA, 'Fetching our geographical data.')


def fill_in_origin(origin: str, data: dict) -> dict:
    if origin:
        for entity in data:
            flds = data[entity]
            for fld in flds:
                if isinstance(flds[fld], str) and ORIGIN in flds[fld]:
                    flds[fld] = flds[fld].replace(ORIGIN, origin)
    return data


CAN_PROV_FIELDS = 'Candian province fields'


@api.route(f'/{CAN_PROV}/{FIELDS}')
class CanProvinceFields(Resource):
    """
    Get the CanProvince fields.
    """
    def get(self):
        """
        Get the CanProvince fields.
        """
        return {CAN_PROV_FIELDS: cpflds.get_flds()}


CAN_PROV_FORM = 'Candian province query form'


@api.route(f'/{CAN_PROV}/{FORM}')
class CanProvinceForm(Resource):
    """
    Get the form for querying the CanProvince data.
    """
    def get(self):
        """
        Get the form for querying the CanProvince data.
        """
        return {CAN_PROV_FORM: cpform.get_form()}


@api.route(f'/{CAN_PROV}/{MAP}')
class CanProvinceMap(Resource):
    """
    This endpoint serves CanProvince data as a dict.
    """
    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.NOT_FOUND.value, 'Data not found')
    @api.doc(params=cpform.get_form_descr())
    def get(self):
        """
        Returns Canadian Province data.
        """
        args = acmn.get_args_from_req(request)
        region = args.get(cpflds.REGION, None)
        if region:
            cps = cpqry.fetch_by_region(region)
        else:
            cps = cpqry.fetch_dict()
        cps = fill_in_origin(request.headers.get(REQ_ORIGIN), cps)
        return {CAN_PROVS: cps}


CAN_REGION_FIELDS = 'Candian region fields'


@api.route(f'/{CAN_REGION}/{FIELDS}')
class CanRegionFields(Resource):
    """
    Get the CanRegion fields.
    """
    def get(self):
        """
        Get the CanRegion fields.
        """
        return {CAN_REGION_FIELDS: crflds.get_flds()}


CAN_REGION_FORM = 'Candian region query form'


@api.route(f'/{CAN_REGION}/{FORM}')
class CanRegionForm(Resource):
    """
    Get the form for querying the CanRegion data.
    """
    def get(self):
        """
        Get the form for querying the CanRegion data.
        """
        return {CAN_REGION_FORM: crform.get_form()}


@api.route(f'/{CAN_REGION}/{MAP}')
class CanRegionMap(Resource):
    """
    This endpoint serves CanRegion data as a dict.
    """

    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.NOT_FOUND.value, 'Data not found')
    @api.doc(params=crform.get_form_descr())
    def get(self):
        """
        Returns Canadian Region data.
        """
        cps = crqry.fetch_dict()
        cps = fill_in_origin(request.headers.get(REQ_ORIGIN), cps)
        return {CAN_REGIONS: cps}


CENSUS_TRACT_FIELDS = 'Census tract fields'


@api.route(f'/{CENSUS_TRACTS}/{FIELDS}')
class CensusTractFields(Resource):
    """
    Get the CensusTract fields.
    """
    def get(self):
        """
        Get the CensusTract fields.
        """
        return {CENSUS_TRACT_FIELDS: ctflds.get_flds()}


CENSUS_TRACT_FORM = 'Census tract query form'


@api.route(f'/{CENSUS_TRACTS}/{FORM}')
class CensusTractForm(Resource):
    """
    Get the form for querying the census tract data.
    """
    def get(self):
        """
        Get the form for querying the census tract data.
        """
        return {CENSUS_TRACT_FORM: ctform.get_form()}


@api.route(f'/{CENSUS_TRACTS}/{MAP}')
class CensusTractMap(Resource):
    """
    This endpoint serves US County data as a dict.
    """

    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.NOT_FOUND.value, 'Data not found')
    @api.doc(params={ctflds.COUNTY_CODE: 'County code'})
    def get(self):
        """
        Returns US census tract data.
        """
        args = acmn.get_args_from_req(request)
        county = args.get(ctflds.COUNTY_CODE, None)
        try:
            if county:
                ctracts = ctqry.fetch_by_county(county)
            else:
                ctracts = ctqry.fetch_dict()
            if ctracts is None:
                raise wz.NotFound(f'No data for: {args}')
        except ValueError as e:
            raise wz.BadRequest(f'Bad param: {str(e)}')
        return {CENSUS_TRACTS: ctracts}


@api.route(f'/{CENSUS_TRACTS}/{RETRIEVE}/<code>')
class CensusTractRetrieve(Resource):
    """
    Get a single US census tract.
    """
    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.NOT_FOUND.value, 'Data not found')
    def get(self, code):
        ctract = ctqry.fetch_by_code(code)
        if ctract:
            return ctract
        else:
            raise wz.NotFound(f'No census tract with {code=}')


COUNTRY_FIELDS = 'Country fields'


@api.route(f'/{COUNTRIES}/{FIELDS}')
class CountryFields(Resource):
    """
    Get the Country fields.
    """
    def get(self):
        """
        Get the Country fields.
        """
        return {COUNTRY_FIELDS: ctrflds.get_flds()}


COUNTRY_FORM = 'Country query form'


@api.route(f'/{COUNTRIES}/{FORM}')
class CountryForm(Resource):
    """
    Get the form for querying the Country data.
    """
    def get(self):
        """
        Get the form for querying the Country data.
        """
        return {COUNTRY_FORM: ctrform.get_form()}


@api.route(f'/{COUNTRIES}/{MAP}')
class CountryMap(Resource):
    """
    This endpoint serves country data as a dict.
    """

    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.NOT_FOUND.value, 'Data not found')
    @api.doc(params=ctrform.get_form_descr())
    def get(self):
        """
        Returns country data.
        """
        args = acmn.get_args_from_req(request)
        subreg = args.get(unsregflds.UN_SUBREGION, None)
        if not subreg:
            countries = ctrqry.fetch_dict()
        else:
            countries = ctrqry.fetch_by_subregion(subreg)
        countries = fill_in_origin(request.headers.get(REQ_ORIGIN),
                                   countries)
        return {COUNTRIES: countries}


@api.route(f'/{COUNTRIES}/{CHOICES}')
class CountryChoices(Resource):
    """
    This endpoint presents countries as choices for a pick list.
    """
    def get(self):
        """
        Presents countries as choices for a pick list.
        """
        return {"Countries": ctrqry.get_choices()}


@api.route(f'/{USCNT}/{RETRIEVE}/<fips>')
class USCountyRetrieve(Resource):
    """
    Get a single US county.
    """
    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.NOT_FOUND.value, 'Data not found')
    def get(self, fips):
        county = cntqry.fetch_by_code(fips)
        if county:
            return county
        else:
            raise wz.NotFound(f'No county with {fips=}')


USCNT_FIELDS = 'US County fields'


@api.route(f'/{USCNT}/{FIELDS}')
class USCountyFields(Resource):
    """
    Get the USCNT fields.
    """
    def get(self):
        """
        Get the USCNT fields.
        """
        return {USCNT_FIELDS: cntflds.get_flds()}


USCNT_FORM = 'US County query form'


@api.route(f'/{USCNT}/{FORM}')
class USCountyForm(Resource):
    """
    Get the form for querying the USCNT data.
    """
    def get(self):
        """
        Get the form for querying the USCNT data.
        """
        return {USCNT_FORM: cntform.get_form()}


@api.route(f'/{USCNT}/{MAP}')
class USCountyMap(Resource):
    """
    This endpoint serves US County data as a dict.
    """

    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.NOT_FOUND.value, 'Data not found')
    @api.doc(params=cntform.get_form_descr())
    def get(self):
        """
        Returns US County data.
        """
        args = acmn.get_args_from_req(request)
        state = args.get(cntflds.STATE, None)
        try:
            if state:
                counties = cntqry.fetch_by_state(state)
            else:
                counties = cntqry.fetch_dict()
            if counties is None:
                raise wz.NotFound(f'No data for: {args}')
            counties = fill_in_origin(request.headers.get(REQ_ORIGIN),
                                      counties)
        except ValueError as e:
            raise wz.BadRequest(f'Bad param: {str(e)}')
        return {USCNTS: counties}


@api.route(f'/{MSA}/{RETRIEVE}/<fips>')
class MSARetrieve(Resource):
    """
    Get a single US MSA.
    """
    @api.response(HTTPStatus.OK, 'Success')
    @api.response(HTTPStatus.NOT_FOUND, 'Data not found')
    def get(self, fips):
        msa = msaqry.fetch_by_code(fips)
        if msa:
            return msa
        else:
            raise wz.NotFound(f'No MSA with {fips=}')


MSA_FIELDS = 'MSA fields'


@api.route(f'/{MSA}/{FIELDS}')
class MSAFields(Resource):
    """
    Get the MSA fields.
    """
    def get(self):
        """
        Get the MSA fields.
        """
        return {MSA_FIELDS: msaflds.get_flds()}


MSA_FORM = 'MSA query form'


@api.route(f'/{MSA}/{FORM}')
class MSAForm(Resource):
    """
    Get the form for querying the MSA data.
    """
    def get(self):
        """
        Get the form for querying the MSA data.
        """
        return {MSA_FORM: msaform.get_form()}


@api.route(f'/{MSA}/{MAP}')
class MSAMap(Resource):
    """
    This endpoint serves MSA data as a dict.
    """

    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.NOT_FOUND.value, 'Data not found')
    @api.doc(params=msaform.get_form_descr())
    def get(self):
        """
        Returns MSA data.
        """
        args = acmn.get_args_from_req(request)
        state = args.get(msaqry.STATES, None)
        try:
            if state:
                msas = msaqry.fetch_by_state(state)
            else:
                msas = msaqry.fetch_dict()
            if msas is None:
                raise wz.NotFound(f'No data for: {args}')
        except ValueError as e:
            raise wz.BadRequest(f'Bad param: {str(e)}')
        return {MSAS: msas}


USREGION_FIELDS = 'USRegion fields'


@api.route(f'/{USREGION}/{FIELDS}')
class USRegionFields(Resource):
    """
    Get the USRegion fields.
    """
    def get(self):
        """
        Get the USRegion fields.
        """
        return {USREGION_FIELDS: regflds.get_flds()}


USREGION_FORM = 'USRegion query form'


@api.route(f'/{USREGION}/{FORM}')
class USRegionForm(Resource):
    """
    Get the form for querying the USRegion data.
    """
    def get(self):
        """
        Get the form for querying the USRegion data.
        """
        return {USREGION_FORM: regform.get_form()}


@api.route(f'/{USREGION}/{MAP}')
class USRegionMap(Resource):
    """
    This endpoint serves USRegion data as a dict.
    """
    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.NOT_FOUND.value, 'Data not found')
    @api.doc(params=regform.get_form_descr())
    def get(self):
        """
        Returns USRegion data.
        """
        regs = regqry.fetch_dict()
        regs = fill_in_origin(request.headers.get(REQ_ORIGIN), regs)
        return {USREGIONS: regs}


USDIVISION_FIELDS = 'USDivision fields'


@api.route(f'/{USDIVISION}/{FIELDS}')
class USDivisionFields(Resource):
    """
    Get the USDivision fields.
    """
    def get(self):
        """
        Get the USDivision fields.
        """
        return {USDIVISION_FIELDS: divflds.get_flds()}


USDIVISION_FORM = 'USDivision query form'


@api.route(f'/{USDIVISION}/{FORM}')
class USDivisionForm(Resource):
    """
    Get the form for querying the USDivision data.
    """
    def get(self):
        """
        Get the form for querying the USDivision data.
        """
        return {USDIVISION_FORM: divform.get_form()}


@api.route(f'/{USDIVISION}/{MAP}')
class USDivisionMap(Resource):
    """
    This endpoint serves USDivision data as a dict.
    """

    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.NOT_FOUND.value, 'Data not found')
    @api.doc(params=divform.get_form_descr())
    def get(self):
        """
        Returns USDivision data.
        """
        args = acmn.get_args_from_req(request)
        reg = args.get(divqry.REGION, None)
        if not reg:
            divs = divqry.fetch_dict()
        else:
            divs = divqry.fetch_by_region(reg)
        divs = fill_in_origin(request.headers.get(REQ_ORIGIN), divs)
        return {USDIVISIONS: divs}


@api.route(f'/{USDIVISION}/{RETRIEVE}/<code>')
class USDivisionRetrieve(Resource):
    """
    Get a single US division.
    """
    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.NOT_FOUND.value, 'Data not found')
    def get(self, code):
        div = divqry.fetch_by_code(code)
        if div:
            return div
        else:
            raise wz.NotFound(f'No division with {code=}')


@api.route(f'/{USSTATE}/{CHOICES}')
class USStateChoices(Resource):
    """
    This endpoint presents US states as choices for a pick list.
    """
    def get(self):
        """
        Presents US states as choices for a pick list.
        """
        return {"States": staqry.get_choices()}


USSTATE_FIELDS = 'USState fields'


@api.route(f'/{USSTATE}/{FIELDS}')
class USStateFields(Resource):
    """
    Get the USState fields.
    """
    def get(self):
        """
        Get the USState fields.
        """
        return {USSTATE_FIELDS: staflds.get_flds()}


USSTATE_FORM = 'USState query form'


@api.route(f'/{USSTATE}/{FORM}')
class USStateForm(Resource):
    """
    Get the form for querying the USState data.
    """
    def get(self):
        """
        Get the form for querying the USState data.
        """
        return {USSTATE_FORM: staform.get_form()}


@api.route(f'/{USSTATE}/{MAP}')
class USStateMap(Resource):
    """
    This endpoint serves USState data as a dict.
    """
    @api.response(HTTPStatus.OK.value, 'Success')
    @api.doc(params=staform.get_form_descr())
    def get(self):
        """
        Returns US state data as a dictionary.
        We must fill in the request origin in the URL for some links.
        """
        args = acmn.get_args_from_req(request)
        div = args.get(staqry.DIVISION, None)
        if div:
            states = staqry.fetch_by_div(div)
        else:
            states = staqry.fetch_dict()
        states = fill_in_origin(request.headers.get(REQ_ORIGIN), states)
        return {USSTATES: states}


@api.route(f'/{USSTATE}/{RETRIEVE}/<code>')
class USStateRetrieve(Resource):
    """
    Get a single US state.
    """
    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.NOT_FOUND.value, 'Data not found')
    def get(self, code):
        state = staqry.fetch_by_code(code)
        if state:
            return state
        else:
            raise wz.NotFound(f'No state found with {code=}')


USSTATE_YR_FIELDS = 'US state yearly fields'


@api.route(f'/{USSTATE_YR}/{FIELDS}')
class USStateYrFields(Resource):
    """
    Get the US state yearly fields.
    """
    def get(self):
        """
        Get the CensusTract fields.
        """
        return {USSTATE_YR_FIELDS: syflds.get_flds()}


@api.route(f'/{USSTATE_YR}/{REPORT}/{BALANCE}/<state>/<year>')
class USStateBalanceReport(Resource):
    """
    Get the loan balance report for a state.
    """
    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.NOT_FOUND.value, 'Data not found')
    def get(self, state, year):
        balance_rpt = syqry.state_balance_rpt(state, year)
        if balance_rpt:
            return balance_rpt
        else:
            raise wz.NotFound(f'No data found for {state=} and {year=}')


@api.route(f'/{USSTATE_YR}/{REPORT}/{RES_BALANCE}/<state>/<year>')
class USStateResBalanceReport(Resource):
    """
    Get the loan balance report for a state.
    """
    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.NOT_FOUND.value, 'Data not found')
    def get(self, state, year):
        balance_rpt = syqry.state_res_balance_rpt(state, year)
        if balance_rpt:
            balance_rpt[TITLE] = RES_BAL_TITLE
            return balance_rpt
        else:
            raise wz.NotFound(f'No data found for {state=} and {year=}')


@api.route(f'/{USSTATE_YR}/{REPORT}/{MULTI_BALANCE}/<state>/<year>')
class USStateMultiBalanceReport(Resource):
    """
    Get the loan balance report for a state.
    """
    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.NOT_FOUND.value, 'Data not found')
    def get(self, state, year):
        balance_rpt = syqry.state_multi_balance_rpt(state, year)
        if balance_rpt:
            balance_rpt[TITLE] = MULTI_BAL_TITLE
            return balance_rpt
        else:
            raise wz.NotFound(f'No data found for {state=} and {year=}')


@api.route(f'/{USSTATE_YR}/{REPORT}/{DELIQ}/<state>/<year>')
class USStateDeliqReport(Resource):
    """
    Get the loan deliquency report for a state.
    """
    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.NOT_FOUND.value, 'Data not found')
    def get(self, state, year):
        deliq_rpt = syqry.state_deliq_rpt(state, year)
        if deliq_rpt:
            deliq_rpt[TITLE] = DELIQ_TITLE
            return deliq_rpt
        else:
            raise wz.NotFound(f'No data found for {state=} and {year=}')


@api.route(f'/{USSTATE_YR}/{REPORT}/{DEBT}/<state>/<year>')
class USStateDebtReport(Resource):
    """
    Get the debt report for a state.
    """
    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.NOT_FOUND.value, 'Data not found')
    def get(self, state, year):
        debt_rpt = syqry.state_debt_rpt(state, year)
        if debt_rpt:
            debt_rpt[TITLE] = DEBT_TITLE
            return debt_rpt
        else:
            raise wz.NotFound(f'No data found for {state=} and {year=}')


@api.route(f'/{USSTATE_YR}/{REPORT}/{YRLY_DEBT}/<state>')
class USStateYearlyDebtReport(Resource):
    """
    Get the yearly debt report for a state.
    """
    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.NOT_FOUND.value, 'Data not found')
    def get(self, state):
        debt_rpt = syqry.state_yearly_debt_rpt(state)
        if debt_rpt:
            return debt_rpt
        else:
            raise wz.NotFound(f'No data found for {state=}')


@api.route(f'/{USSTATE_YR}/{REPORT}/{YRLY_DELIQ}/<state>')
class USStateYearlyDeliqReport(Resource):
    """
    Get the yearly delinquency report for a state.
    """
    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.NOT_FOUND.value, 'Data not found')
    def get(self, state):
        deliq_rpt = syqry.state_yearly_deliq_rpt(state)
        if deliq_rpt:
            return deliq_rpt
        else:
            raise wz.NotFound(f'No data found for {state=}')


UNREGION_FIELDS = 'UNRegion query fields'


@api.route(f'/{UN_REGION}/{FIELDS}')
class UNRegionFields(Resource):
    """
    Get the UNRegion fields.
    """
    def get(self):
        """
        Get the UNRegion fields.
        """
        return {UNREGION_FIELDS: unregflds.get_flds()}


UNREGION_FORM = 'UNRegion query form'


@api.route(f'/{UN_REGION}/{FORM}')
class UNRegionForm(Resource):
    """
    Get the form for querying the UNRegion data.
    """
    def get(self):
        """
        Get the form for querying the UNRegion data.
        """
        return {UNREGION_FORM: unregform.get_form()}


@api.route(f'/{UN_REGION}/{MAP}')
class UNRegionMap(Resource):
    """
    This endpoint serves UNRegion data as a dict.
    """

    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.NOT_FOUND.value, 'Data not found')
    @api.doc(params=unregform.get_form_descr())
    def get(self):
        """
        Returns UNRegion data.
        """
        regs = unregqry.fetch_dict()
        regs = gent.add_md_link(request.headers.get(REQ_ORIGIN),
                                regs,
                                UN_REGION)
        return {UNREGIONS: regs}


UNSUBREGION_FIELDS = 'UN SubRegion query fields'


@api.route(f'/{UNSUBREGION}/{FIELDS}')
class UNSubRegionFields(Resource):
    """
    Get the UNSubRegion fields.
    """
    def get(self):
        """
        Get the UNSubRegion fields.
        """
        return {UNSUBREGION_FIELDS: unsregflds.get_flds()}


UNSUBREGION_FORM = 'UNSubRegion query form'


@api.route(f'/{UNSUBREGION}/{FORM}')
class UNSubRegionForm(Resource):
    """
    Get the form for querying the UNSubRegion data.
    """
    def get(self):
        """
        Get the form for querying the UNSubRegion data.
        """
        return {UNSUBREGION_FORM: unsregform.get_form()}


@api.route(f'/{UNSUBREGION}/{MAP}')
class UNSubRegionMap(Resource):
    """
    This endpoint serves UNSubRegion data as a dict.
    """

    @api.response(HTTPStatus.OK.value, 'Success')
    @api.response(HTTPStatus.NOT_FOUND.value, 'Data not found')
    @api.doc(params=unsregform.get_form_descr())
    def get(self):
        """
        Returns UNSubRegion data.
        """

        args = acmn.get_args_from_req(request)
        reg = args.get(UN_REGION, None)
        subregs = unsregqry.fetch_by_region(reg=reg)
        subregs = fill_in_origin(request.headers.get(REQ_ORIGIN), subregs)
        return {UNSUBREGIONS: subregs}
