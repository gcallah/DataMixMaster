from api_server.consts import (PASS_PHRASE)

import backendcore.data.form_filler as ff
import backendcore.data.fields as flds

import sfa.securities.sec_type_query as sqry


SEC_TYPE = 'sec_type'
SEC_TYPE_PROMPT = 'Security type:'


INSTRUCTIONS_FLD = {
    ff.FLD_NM: 'Instructions',
    ff.QSTN: 'Leave all fields blank to see all glossary entries.',
    ff.INSTRUCTIONS: True,
}

SEC_SRCH_FORM_FLD = {
    ff.FLD_NM: SEC_TYPE,
    ff.QSTN: 'Security type:',
    ff.PARAM_TYPE: ff.QUERY_STR,
    ff.CHOICES: sqry.get_choices(),
    ff.MULTI: True,
    ff.DEFAULT: ff.ALL,
}

SEC_TYPE_FLD = {
    ff.DISP_NAME: 'Security type',
    ff.DESCR: 'Which security type the entry relates to.',
    flds.MAP: sqry.get_choices(),
}

PASS_FORM_FLD = {
    ff.FLD_NM: PASS_PHRASE,
    ff.QSTN: 'Pass phrase:',
    ff.INPUT_TYPE: ff.PASSWORD,
}

CREATE_SEC_FORM_FLD = {
    ff.FLD_NM: SEC_TYPE,
    ff.QSTN: SEC_TYPE_PROMPT,
    ff.CHOICES: sqry.get_choices(),
    ff.DEFAULT: sqry.get_default(),
    ff.OPT: False,
}
