
"""
Module dealing with AQL post join instructions.
"""

import common.time_fmts as tfmt
import datasource.sort_order as sord
import datasource.data_frame as dfr
import datasource.missing_data as md
import report.rpt_params as rparam
import aql.aql_entities as aent

DS = aent.DS

SORT = rparam.SORT
TITLE = 'title'
START = 'start'
ORIENT = 'orient'
DEF_ORIENT = dfr.DEF_DF_JSON_ORIENT

ASC = sord.ASC
DESC = sord.DESC

MISSING_DATA = rparam.MISSING_DATA
STRIP_NAN = 'strip_nan'
NO_FILTER = 'no_filter'
DEF_MD = md.REMOVE
TEST_MD = md.REMOVE

POST_JOIN = 'post-join'


class Title(aent.AQLField):
    """
    Holds final name of DataSet.
    """
    def __init__(self, orient):
        super().__init__(TITLE, orient)

    def exec(self, **kwargs):
        """
        Gives the DataSet a new title, if one exists in the
        Title object.
        """
        dset = aent._check_for_data_set(self.name, kwargs)
        if self.value:
            print(f'Setting name to {self.value=}')
            dset.set_name(self.value)
        return dset


class Orient(aent.AQLField):
    """
    Reorients a DataSet
    """
    def __init__(self, orient):
        if not dfr.is_valid_orient(orient):
            raise ValueError(f'Invalid dframe orientation: {orient=}')
        super().__init__(ORIENT, orient)

    def exec(self, **kwargs):
        """
        Gives the DataSet a new title.
        """
        aent._check_for_data_set(self.name, kwargs)
        kwargs[DS].orient(self.value)
        return kwargs[DS]


class Sort(aent.AQLField):
    """
    Sorts a DataSet
    """
    def __init__(self, order):
        if not sord.is_valid_order(order):
            raise ValueError(f'Invalid sort order: {order=}')
        super().__init__(rparam.SORT, order)

    def exec(self, **kwargs):
        """
        Returns a sorted DataSet.
        """
        print('Sorting in aql_post_join')
        dset = aent._check_for_data_set(self.name, kwargs)
        dset.sort(self.value)
        return dset


class Start(aent.AQLField):
    """
    Holds the DataSet's desired start datetime.
    """
    def __init__(self, date):
        if not tfmt.is_valid_date(date):
            raise ValueError(f'Invalid {date=} in Start constructor.')
        super().__init__(START, date)

    def exec(self, **kwargs):
        """
        Filters out rows before the start datetime.
        """
        aent._check_for_data_set(self.name, kwargs)
        return kwargs[DS].filter_start(self.value)


class MissingData(aent.AQLField):
    """
    How do we handle missing data?
    """
    def __init__(self, md_handler):
        if md_handler == STRIP_NAN:  # temporary kludge!
            md_handler = md.REMOVE
        elif md_handler == NO_FILTER:  # temporary kludge!
            md_handler = md.LEAVE
        if not md.is_valid_md_handling(md_handler):
            raise ValueError(f'Bad param in MissingData: {md_handler=}')
        super().__init__(MISSING_DATA, md_handler)

    def exec(self, **kwargs):
        """
        Handles missing data with the method passed in the constructor.
        """
        aent._check_for_data_set(self.name, kwargs)
        dset = kwargs[DS]
        dset.fill_missing_data(method=self.value)
        return dset


class PostJoin(aent.AQLDict):
    """
    Holds instructions for post-join DataSet modifications.
    """
    def exec(self, **kwargs):
        """
        Modifies a DataSet after it's been joined.
        """
        aent._check_for_data_set(self.name, kwargs)
        for comp in self.components:
            kwargs[DS] = self.components[comp].exec(**kwargs)
        return kwargs


"""
Here are the parsers for these instructions:
For this next set of parse functions (and many others),
the object constructors check for good input, so we won't check here.
"""


def parse_missing_data(md_hndlr: str) -> MissingData:
    return MissingData(md_hndlr)


def parse_start(date: str) -> Start:
    return Start(date)


def parse_title(title: str) -> Title:
    return Title(title)


def parse_orient(orient: str) -> Orient:
    return Orient(orient)


def parse_sort(order: str) -> Sort:
    """
    `order` must be in sord.get_valid_orders()
    It appears we allow AQL to be case insensitive
    """
    right_case_order = order
    if sord.get_order_code_case() == sord.LOWER:
        right_case_order = order.lower()
    else:
        right_case_order = order.upper()
    if right_case_order not in sord.get_valid_orders():
        raise ValueError(f'Bad sort order in parse_sort: {order=}')
    return Sort(right_case_order)


POST_JOIN_INSTR = {
    TITLE: parse_title,
    START: parse_start,
    aent.MISSING_DATA: parse_missing_data,
    ORIENT: parse_orient,
    SORT: parse_sort
}


def parse_post_join_instr(instr, param):
    if instr not in POST_JOIN_INSTR:
        raise ValueError(f"Unknown post-join instr: {instr}")
    return POST_JOIN_INSTR[instr](param)


def parse_post_join(section: dict) -> aent.AQLDict:
    """
    A post-join section is a dict of post-join instructions.
    """
    if not section:
        raise ValueError("Post-join contains no post-join instr.")
    pj_instrs = dict()
    for instr, param in section.items():
        pj_instrs[instr] = parse_post_join_instr(instr, param)
    return PostJoin(POST_JOIN, pj_instrs)


def create_empty_post_join() -> PostJoin:
    return PostJoin(POST_JOIN, {})
