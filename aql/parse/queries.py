# Copyright © 2021 API MixMaster LLC. All rights reserved.

"""
Module for parsing the queries section of an AQL query.
"""
from aql.aql_obj import (
    AQLList, AQLObject, AQLDict, AQLSourceID, AQLIndexShift, AQLRowSpec,
    AQLRowCond, NameColTI, TypeColTI, FormatColTI, RenameColTI, AQLColSpecs,
    ResampleColTI, AQLQuery, AQLColSpec, AQLIndexSpec
)
from aql.common import (
    COLS, ROWS, INDEX, QUERIES, QUERY, ID, NAME, TYPE, FUNC,
    RENAME, COND, SHIFT, CLOSED, LABEL, COL_TI, ROW_TI, FORMAT, RESAMPLE
)
from exceptions.exceptions import BadQueryError


def parse_func(ti: str) -> AQLObject:
    """
    A func resample param is a string.
    """
    return AQLObject(ti)


def parse_closed(ti: str) -> AQLObject:
    """
    A closed resample param is a string.
    """
    return AQLObject(ti)


def parse_label(ti: str) -> AQLObject:
    """
    A label resample param is a string.
    """
    return AQLObject(ti)


RESAMPLE_PARAM = {
    FUNC: parse_func,
    CLOSED: parse_closed,
    LABEL: parse_label,
}


def parse_resample_ti(nm, param):
    """
    RESAMPLE PARAM NAME and RESAMPLE PARAM
    """
    if nm not in RESAMPLE_PARAM:
        raise BadQueryError(f"Unknown resample TI {nm}")
    return RESAMPLE_PARAM[nm](param)


def parse_resample(ti: dict):
    """
    A resample spec is one or more of
        RESAMPLE_PARAM_NAME: RESAMPLE PARAM
    """
    print(f"In parse_query_sec")
    if not ti:
        raise BadQueryError("Resample has no instructions.")
    dct = dict()
    for nm, param in ti.items():
        dct[nm] = parse_resample_ti(nm, param)
    return ResampleColTI(RESAMPLE, dct)


def parse_name(ti: str) -> NameColTI:
    """
    A name TI is a string.
    """
    return NameColTI(ti)


def parse_type(ti: str) -> TypeColTI:
    """
    A type TI is a string.
    """
    return TypeColTI(ti)


def parse_format(ti: str) -> FormatColTI:
    """
    A format TI is a string.
    """
    return FormatColTI(ti)


def parse_rename(ti: str) -> RenameColTI:
    """
    A rename TI is a string.
    """
    return RenameColTI(ti)


DEF_COL_TIS_ORDER = [NAME, TYPE, RESAMPLE, FORMAT, RENAME]
COL_TIS = {
    NAME: parse_name,
    TYPE: parse_type,
    RESAMPLE: parse_resample,
    FORMAT: parse_format,
    RENAME: parse_rename
}


def parse_col_TIs(ti: dict) -> AQLDict:
    """
    Col Transformation Instructions are a dictionary of col instructions. So:
        COL_TIS_NAME: COL_TIS_BODY
    """
    print("In parse_col_TIs")
    dct = dict()
    for key in ti:
        if key not in COL_TIS:
            raise BadQueryError(f"Invalid column transformation: {key}")
        dct[key] = COL_TIS[key](ti[key])
    return AQLColSpec(COL_TI, dct, DEF_COL_TIS_ORDER)


def parse_col_spec(col_spec: dict) -> AQLColSpecs:
    """
    The column spec is a list of column transformation instructions.
    """
    print("In parse_cols")
    lst = []
    for elm in col_spec:
        lst.append(parse_col_TIs(elm))
    return AQLColSpecs(COLS, lst)


def parse_row_cond(ti: str) -> AQLRowCond:
    """
    A row condition is a string.
    """
    print("In cond")
    return AQLRowCond(ti)


ROW_TIS = {
    COND: parse_row_cond
}


def parse_row_TIs(ti: dict) -> AQLDict:
    """
    Row Transformation Instructions are a dictionary of row instructions. So:
        ROW_TIS_NAME: ROW_TIS_BODY
    """
    print("In parse_row_TIs")
    dct = dict()
    for key in ti:
        if key not in ROW_TIS:
            raise BadQueryError(f"Invalid row transformation: {key}")
        dct[key] = ROW_TIS[key](ti[key])
    return AQLDict(ROW_TI, dct)


def parse_row_spec(row_spec: list) -> AQLRowSpec:
    """
    The row spec is a list of row transformation instructions.
    """
    print("In parse_rows")
    lst = []
    for elm in row_spec:
        lst.append(parse_row_TIs(elm))
    return AQLRowSpec(ROWS, lst)


def parse_index_shift(ti: str) -> AQLIndexShift:
    """
    An index shift is a string.
    """
    print(f"In parse_shift {ti}")
    return AQLIndexShift(ti)


INDEX_TIS = {
    SHIFT: parse_index_shift
}


def parse_index(index_spec: dict) -> AQLDict:
    """
    The index spec is a dictionary of index transformation instructions.
    So one or more of
        INDEX_TRANS_NAME: INDEX_TRANS_BODY
    """
    print(f"In parse_index {index_spec}")
    dct = dict()
    for nm, ti in index_spec.items():
        if nm not in INDEX_TIS:
            raise BadQueryError(f"Invalid index transformation: {nm}")
        dct[nm] = INDEX_TIS[nm](ti)
    return AQLIndexSpec(INDEX, dct)


def parse_source_id(id_spec: str) -> AQLSourceID:
    """
    The api id is a string
    """
    return AQLSourceID(id_spec)


DEF_QUERY_SPEC_ORD = [ID, INDEX, ROWS, COLS]

QUERY_SPECS = {
    ID: parse_source_id,
    INDEX: parse_index,
    ROWS: parse_row_spec,
    COLS: parse_col_spec,
}


def parse_query_spec(spec_nm: str, spec: dict) -> AQLObject:
    """
    An Query Specification is dictionary with one or more of
        SPEC_NAME: SPEC_BODY
    """
    print(f"In parse_query_spec")
    if spec_nm not in QUERY_SPECS:
        raise BadQueryError(f"Unknown query spec name: {spec_nm}")
    print(f"Recognized query spec {spec_nm}")
    return QUERY_SPECS[spec_nm](spec)


def parse_query_sec(query_specs: dict) -> AQLDict:
    """
    An Query Section is comprised of one or more Query Specifications
    """
    print(f"In parse_query_sec")
    if not query_specs:
        raise BadQueryError("Query contains no query specs.")
    dct = dict()
    for spec_nm, spec in query_specs.items():
        dct[spec_nm] = parse_query_spec(spec_nm, spec)
    return AQLQuery(QUERY, dct, order=DEF_QUERY_SPEC_ORD)


def parse_queries(section: list) -> AQLList:
    """
    The Queries Section is a list of of zero or more Query Sections.
    """
    print(f"In parse_queries {section}")
    if not section:
        return AQLList(QUERIES, [AQLObject(None)])
    query_secs = []
    for spec in section:
        query_secs.append(parse_query_sec(spec))
    return AQLList(
        name=QUERIES,
        lst=query_secs
    )
