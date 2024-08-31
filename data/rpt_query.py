"""
Handles stored reports.
"""
import backendcore.common.time_fmts as tfmt
import backendcore.data.db_connect as dbc
import backendcore.users.query as uqry

import backendcore.api.common as acmn
from common.api_consts import NAME

import data.rpt_dest as rd

EDIT_GRP = uqry.EDIT_GRP_FLD

RPT_COLLECT = 'reports'
RPT_ID = '_id'
RPT_TEXT = 'rpt_text'
RPT_TITLE = 'rpt_title'
USER = 'user'
CREATE_DATE = 'create_date'
EXPIRE_DATE = 'expire_date'
QRY_PARAMS = 'qry_params'
SECTIONS = 'sections'
USER_COLS = 'user_cols'
COL_NAME = 'name'
COL_FORMULA = 'expression'

# hide the rd module from the outside world:
RPT_DEST = rd.DEST_NM
fetch_rpt_dests = rd.fetch_rpt_dests


def create_sections(sections: list):
    sects_obj = RptSections(sections)
    return sects_obj.get_sections()


def _get_rpt_fields(qry_params: str, user: str, sections: list,
                    rpt_title: str, exp_date=None, rpt_text=None,
                    user_cols=None, rpt_dest=None):
    rpt = {}
    # We will validate the query string with this:
    acmn.get_args_from_str(qry_params)  # will throw exception if invalid
    rpt[QRY_PARAMS] = qry_params
    if not uqry.user_exists(user):
        raise ValueError(f'Invalid {user=}')
    rpt[USER] = user
    rpt[CREATE_DATE] = tfmt.get_today()
    # If we have an expire_date, it must be a date!
    if exp_date and not tfmt.is_valid_date(exp_date):
        raise ValueError(f'Invalid {exp_date=}')
    rpt[EXPIRE_DATE] = exp_date
    rpt[RPT_TEXT] = rpt_text
    if not rpt_title:
        raise ValueError('A report must have a title.')
    rpt[RPT_TITLE] = rpt_title
    rpt[USER_COLS] = user_cols
    rpt[SECTIONS] = create_sections(sections)
    return rpt


def create_rpt(qry_params: str, user: str, sections: list,
               rpt_title: str, exp_date=None, rpt_text=None,
               user_cols=None, rpt_dest=None):
    db_nm = dbc.setup_connection(dbc.API_DB)
    rpt = _get_rpt_fields(qry_params, user, sections,
                          rpt_title, user_cols=user_cols,
                          exp_date=exp_date, rpt_text=rpt_text,
                          rpt_dest=rpt_dest)
    # If we have a rpt_dest, it must be in our db!
    if rpt_dest:
        if not rd.exists(rpt_dest):
            raise ValueError(f'{rpt_dest} is not a valid report dest')
        elif not rd.is_valid_user(rpt_dest, user):
            raise PermissionError(f'{user} does not have permission '
                                  + 'to save {rpt_dest}')
        else:
            edit_grp_nm = uqry.get_users_edit_grp(user)
            if edit_grp_nm is not None:
                rpt[EDIT_GRP] = edit_grp_nm
            rpt[rd.DEST_NM] = rpt_dest
            # And we update, not insert, cause we want only one
            # of these! But set `upsert = True` in case it is the first
            # save
            rpt_id = dbc.upsert_doc(db_nm, RPT_COLLECT,
                                    {rd.DEST_NM: rpt_dest}, rpt)
    else:
        # We're going to update, not insert, because we need one
        # saved report per user/rpt_name combo.
        # upsert will insert the first one.
        rpt_id = dbc.upsert_doc(db_nm, RPT_COLLECT,
                                {USER: user, RPT_TITLE: rpt_title},
                                rpt)

    return rpt_id


def del_rpt(rpt_id: str):
    db_nm = dbc.setup_connection(dbc.API_DB)
    if not exists(rpt_id):
        raise ValueError(f'{rpt_id} is not in the database')
    return dbc.del_by_id(db_nm, RPT_COLLECT, rpt_id)


def get_rpt_id(rpt: dict):
    return rpt[str(RPT_ID)]


def fetch_rpt(rpt_key: str):
    """
    rpt_key must be unique in our db, so we can fetch a unique
    record based on just rpt_key.
    """
    db_nm = dbc.setup_connection(dbc.API_DB)
    if rd.exists(rpt_key):
        return dbc.fetch_one(db_nm, RPT_COLLECT, {RPT_DEST: rpt_key})
    else:
        if not dbc.is_valid_id(rpt_key):
            return None
        else:
            return dbc.fetch_by_id(db_nm, RPT_COLLECT, rpt_key)


def fetch_rpts_by(fld_nm: str, val: str):
    db_nm = dbc.setup_connection(dbc.API_DB)
    rpt_list = []
    rpts = dbc.select(db_nm, RPT_COLLECT, {fld_nm: val})
    for rpt in rpts:
        # Don't return reports with missing or empty titles.
        if RPT_TITLE in rpt and rpt[RPT_TITLE]:
            rpt_list.append(rpt)
    return rpt_list


def fetch_rpts_by_edit_grp(edit_grp: str):
    return fetch_rpts_by(EDIT_GRP, edit_grp)


def fetch_rpts_by_user(user_id: str):
    edit_grp = uqry.get_users_edit_grp(user_id)
    if edit_grp:
        return fetch_rpts_by_edit_grp(edit_grp)
    else:
        return fetch_rpts_by(USER, user_id)


def get_rpt_sections(rpt):
    print(f'In get_rpt_sections, {rpt=}')
    return rpt[SECTIONS]


def is_section_in_rpt(rpt, sect_nm):
    sections = get_rpt_sections(rpt)
    for section in sections:
        if section[NAME] == sect_nm:
            return True
    return False


def exists(rpt_id: str):
    """
    Is this rpt_id already in the reports collection?
    Returns True is so, else False.
    """
    return fetch_rpt(rpt_id) is not None


def is_valid_editor(rpt_id: str, user: str) -> bool:
    """
    For now, only the creator of a report may edit it.
    But someday, we may record teams of users who can edit a report.
    """
    rpt = fetch_rpt(rpt_id)
    if rpt:
        return rpt[USER] == user
    else:
        return False


"""
The class RptSections will deal with recording the order and selection status
of the various sections of a report (e.g., graph, data, stats, etc.).
"""

TEXT = 'text'
ENABLED = 'enabled'
MAND_FLDS = [NAME, TEXT, ENABLED]

GRAPH = 'Graph'
DATA_TABLE = 'Data Table'
STAT_SUMM = 'Statistical Summary'
CORR = 'Correlations'
HIGHER_MOMENTS = 'Notable Moments'
SECT_NAMES = [GRAPH, DATA_TABLE, STAT_SUMM, CORR, HIGHER_MOMENTS]

# We only need one section for sections to be valid.
GOOD_SECTIONS = [
    {NAME: GRAPH, TEXT: 'A graph', ENABLED: True}
]


def is_valid_sect_name(sect_name):
    return sect_name in SECT_NAMES


class RptSections:
    """
    Tracks what sections the user wants for their report.
    We will take the order that the sections are in the list passed
    to the constructor to represent the order the user has chosen.
    I'm not really sure we need a class here. Maybe we'll turn this into a
    function that checks the list.
    """
    def __init__(self, sects_in_order: list):
        if not sects_in_order:
            raise ValueError('At least one section must be passed to '
                             'make a report.')
        remove_sects = []
        for sect in sects_in_order:
            for fld in MAND_FLDS:
                if fld not in sect:
                    raise ValueError(f'Mandatory field {fld=} missing '
                                     'from report sections.')
            if fld == ENABLED and not isinstance(sect[fld], bool):
                raise TypeError('Enabled must be a bool.')
            if not is_valid_sect_name(sect[NAME]):
                remove_sects.append(sect)
        for bad_sect in remove_sects:
            sects_in_order.remove(bad_sect)
        self.sections = sects_in_order

    def get_sections(self):
        return self.sections
