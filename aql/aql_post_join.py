
"""
Module dealing with AQL post join instructions.
"""

import datasource.sort_order as sord
import datasource.data_frame as dfr
import datasource.time_fmts as tfmt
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
TEST_MD = STRIP_NAN

POST_JOIN = 'post-join'


class Title(aent.AQLField):
    """
    Holds final name of DataSet.
    """
    def __init__(self, orient):
        super().__init__(TITLE, orient)

    def exec(self, **kwargs):
        """
        Gives the DataSet a new title.
        """
        aent._check_for_data_set(self.name, kwargs)
        return kwargs[DS].set_title(self.value)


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
        aent._check_for_data_set(self.name, kwargs)
        dset = kwargs[DS]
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


VALID_MD_HANDLERS = [STRIP_NAN]


def is_valid_md_handler(md_handler):
    return md_handler in VALID_MD_HANDLERS


class MissingData(aent.AQLField):
    """
    How do we handle missing data?
    """
    def __init__(self, md_handler):
        if not is_valid_md_handler(md_handler):
            raise ValueError(f'Bad param in MissingData: {md_handler=}')
        super().__init__(MISSING_DATA, md_handler)

    def exec(self, **kwargs):
        """
        Handles missing data with the method passed in the constructor.
        """
        aent._check_for_data_set(self.name, kwargs)
        dset = kwargs[DS]
        if self.value == STRIP_NAN:
            dset.strip_nan()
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
        for k in self.components:
            kwargs[DS] = self.components[k].exec(**kwargs)
        return kwargs
