from api_server.consts import PASS_PHRASE

import backendcore.data.form_filler as ff
import backendcore.data.fields as flds


INSTRUCTIONS_FLD = {
    ff.FLD_NM: 'Instructions',
    ff.QSTN: 'Leave all fields blank to see all data.',
    ff.INSTRUCTIONS: True,
}

PASS_FORM_FLD = {
    ff.FLD_NM: PASS_PHRASE,
    ff.QSTN: 'Pass phrase:',
    ff.INPUT_TYPE: ff.PASSWORD,
}
