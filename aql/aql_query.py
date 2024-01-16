
"""
Holds AQL classes related to the query section.
"""

import datasource.api_query as aqry

import report.data_set as ds

import aql.aql_entities as aent
import aql.col_transforms as ctrn

ID = 'id'
QUERY = 'query'
QUERIES = 'queries'
QUERY_SPEC_ORDER = [ID, aent.INDEX, aent.ROWS, aent.COLS]


class SourceID(aent.AQLField):
    """
    Holds the ID of the API to call.
    """
    def __init__(self, src_id):
        super().__init__(ID, src_id)

    def exec(self, **kwargs) -> ds.DataSet:
        """
        Calls API and returns DataSet.
        """
        dset = None
        try:
            api_id = self.value
            api_info = aqry.get_data_source(api_id)
            dsrc = aqry.get_data_source(api_id)
            if not api_info:
                raise ValueError(f"No API found with {api_id=}.")
            api_data = aqry.get_data_source_data(api_id,
                                                 data_src=api_info)
            if not api_data:
                raise ValueError(f"No data found for {api_id=}.")
            dset = ds.dset_from_raw_data(api_id, api_info, api_data,
                                         datasource=dsrc)
        except Exception as e:
            print(f'Exception handling src_id: {self.value}')
            print(f'Exception message: {str(e)}')
        if not dset:
            # If we could not construct a DataSet from an API call,
            # we immediately stop exec'ing our AQL program.
            raise NotImplementedError(
                f'A data source {self.value} you included is unavailable. '
                'Our team has been notified and is looking into this.'
            )
        return dset


class AQLQuery(aent.PipelineAQLDict):
    """
    Holds query to fetch and transform a DataSet from a single source.
    """
    def __init__(self, components, order=QUERY_SPEC_ORDER):
        aent._validate_comps(QUERY, components, QUERY_SPEC_ORDER, mandatory=ID)
        super().__init__(QUERY, components, order)
        if aent.COLS not in self.components:
            self.components[aent.COLS] = ctrn.DefaultColSpecs()
            self.order.append(aent.COLS)

    def exec(self, **kwargs) -> ds.DataSet:
        ret = kwargs.copy()
        for k in self.order:
            ret[aent.DS] = self.components[k].exec(**ret)
        return ret[aent.DS]


def create_query_from_id(src_id: str) -> AQLQuery:
    comps = {ID: SourceID(src_id)}
    return AQLQuery(comps)


class AQLQueries(aent.AQLList):
    """
    List of AQL queries.
    """
    def __init__(self, queries):
        for query in queries:
            if not isinstance(query, AQLQuery):
                raise TypeError(f'Bad query in AQLQueries: {type(query)=}')
        super().__init__(QUERIES, queries)

    def exec(self, **kwargs):
        """
        Sequentially executes each element of the list. The return from the
        execution of a prior element may be used in the execution of the
        next.
        """
        kwargs[aent.DSS] = []
        for comp in self.components:
            kwargs[aent.DSS].append(comp.exec(**kwargs))
        return kwargs


def parse_index_shift(shift: str) -> aent.IndexShift:
    """
    An index shift is a string.
    """
    return aent.IndexShift(aent.SHIFT, shift)


INDEX_PARSERS = {
    aent.SHIFT: parse_index_shift
}


def parse_source_id(dsrc_id: str) -> SourceID:
    """
    The dsrc_id identifies a data source.
    """
    return SourceID(dsrc_id)


def parse_index_spec(index_spec: dict) -> aent.AQLDict:
    """
    The index spec is a dictionary of index transformation instructions.
    So one or more of
        INDEX_TRANS_NAME: INDEX_TRANS_ARG
    """
    sub_components = aent.parse_aql_level("Index section", index_spec,
                                          INDEX_PARSERS)
    return aent.IndexSpec(aent.INDEX, sub_components)


def parse_row_cond(ti: str) -> aent.RowCond:
    return aent.RowCond(aent.ROW_COND, ti)


def parse_row_spec(row_spec: list) -> aent.RowSpec:
    """
    The row spec is a list of row conditions.
    """
    conds = []
    for cond in row_spec:
        conds.append(parse_row_cond(cond))
    return aent.RowSpec(aent.ROWS, conds)


QUERY_PARSERS = {
    ID: parse_source_id,
    aent.INDEX: parse_index_spec,
    aent.ROWS: parse_row_spec,
    aent.COLS: ctrn.parse_col_specs,
}
TEST_QUERY_SPEC_NM = ID
TEST_QUERY_SPEC_VAL = 'SOME_API_ID'
TEST_QUERY_SECT = {TEST_QUERY_SPEC_NM: TEST_QUERY_SPEC_VAL}
TEST_QUERIES_SECT = [{TEST_QUERY_SPEC_NM: TEST_QUERY_SPEC_VAL}]


def parse_query_spec(spec_nm: str, spec) -> aent.AQLObject:
    """
    An Query Specification is dictionary with one or more of
        SPEC_NAME: SPEC_BODY
    """
    if spec_nm not in QUERY_PARSERS:
        raise ValueError(f'Bad query specification: {spec_nm=}')
    return QUERY_PARSERS[spec_nm](spec)


def parse_query_sect(query_specs: dict) -> AQLQuery:
    """
    An Query Section is comprised of one or more Query Specifications
    """
    if not query_specs:
        raise ValueError("Query contains no query information.")
    parsed_specs = dict()
    for spec_nm, spec in query_specs.items():
        parsed_specs[spec_nm] = parse_query_spec(spec_nm, spec)
    return AQLQuery(parsed_specs)


def parse_queries(section: list) -> AQLQueries:
    """
    The Queries Section is a list of of zero or more Query Sections.
    """
    if not section:
        return AQLQueries([])
    if not isinstance(section, list):
        raise TypeError(f'Bad type in parse_queries: {section=}')
    query_sects = []
    for spec in section:
        query_sects.append(parse_query_sect(spec))
    return AQLQueries(query_sects)


def create_empty_queries():
    return AQLQueries([])
