import os
import sys
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from scripts.covid_unemp import (
    _get_states, State, _get_includes, HEAD, LOGO, MENU, _get_state_file,
    SCRIPTS_DIR, _set_custom_footnotes, NEW_NAME, _fetch, _fetch_retry,
    _sleep_period, MAX_RETRY
)
from source.data_set import DataSet, Col, DATA_DESCR

DATA_DIR = os.getenv("DATA_DIR", default="./data")


def test_get_states():
    """
    Test that all fifty states + D.C. come from the state file.
    """
    state_file = Path(DATA_DIR) / 'states.csv'

    states = _get_states(state_file)

    exp_states = [
        State('AL', 'Alabama', '1'),
        State('AK', 'Alaska', '2'),
        State('AZ', 'Arizona', '4'),
        State('AR', 'Arkansas', '5'),
        State('CA', 'California', '6'),
        State('CO', 'Colorado', '8'),
        State('CT', 'Connecticut', '9'),
        State('DE', 'Delaware', '10'),
        State('DC', 'Washington D.C.', '11'),
        State('FL', 'Florida', '12'),
        State('GA', 'Georgia', '13'),
        State('HI', 'Hawaii', '15'),
        State('ID', 'Idaho', '16'),
        State('IL', 'Illinois', '17'),
        State('IN', 'Indiana', '18'),
        State('IA', 'Iowa', '19'),
        State('KS', 'Kansas', '20'),
        State('KY', 'Kentucky', '21'),
        State('LA', 'Louisiana', '22'),
        State('ME', 'Maine', '23'),
        State('MD', 'Maryland', '24'),
        State('MA', 'Massachusetts', '25'),
        State('MI', 'Michigan', '26'),
        State('MN', 'Minnesota', '27'),
        State('MS', 'Mississippi', '28'),
        State('MO', 'Missouri', '29'),
        State('MT', 'Montana', '30'),
        State('NE', 'Nebraska', '31'),
        State('NV', 'Nevada', '32'),
        State('NH', 'New Hampshire', '33'),
        State('NJ', 'New Jersey', '34'),
        State('NM', 'New Mexico', '35'),
        State('NY', 'New York', '36'),
        State('NC', 'North Carolina', '37'),
        State('ND', 'North Dakota', '38'),
        State('OH', 'Ohio', '39'),
        State('OK', 'Oklahoma', '40'),
        State('OR', 'Oregon', '41'),
        State('PA', 'Pennsylvania', '42'),
        State('RI', 'Rhode Island', '44'),
        State('SC', 'South Carolina', '45'),
        State('SD', 'South Dakota', '46'),
        State('TN', 'Tennessee', '47'),
        State('TX', 'Texas', '48'),
        State('UT', 'Utah', '49'),
        State('VT', 'Vermont', '50'),
        State('VA', 'Virginia', '51'),
        State('WA', 'Washington', '53'),
        State('WV', 'West Virginia', '54'),
        State('WI', 'Wisconsin', '55'),
        State('WY', 'Wyoming', '56')]

    for exp_state in exp_states:
        _assert_state_fields(states, exp_state)


def _assert_state_fields(states, exp_state):
    """
    Assert there's a state with all of exp_state's fields.
    """
    matching_states = [st for st in states
                       if exp_state.abbr == st.abbr
                       and exp_state.full_nm == st.full_nm]
    assert len(matching_states) == 1


def test_includes():
    """
    Test that certain includes are given in the script.
    """
    includes = _get_includes()

    assert HEAD in includes
    assert LOGO in includes
    assert MENU in includes


def test_get_state_file():
    """
    Test that we can get the state file.
    """
    file_nm = 'states.csv'
    exp_state_file = Path(SCRIPTS_DIR) / file_nm

    with mock.patch.object(sys, 'argv', ['covid_unemp.py', file_nm]):
        state_file = _get_state_file()

    assert state_file == exp_state_file


def test_custom_footnotes():
    ds = DataSet(
        name='test ds',
        descr='test ds',
        cols=[
            Col(name='a', footnotes={DATA_DESCR: "i will be replaced :'( "}),
            Col(name='b', footnotes={DATA_DESCR: "i will stay :) "})
        ]
    )

    # only the NEW_NAME needs to match the column name. The assumption is
    # the footnotes are modified *after* the NEW_NAME is assigned to the
    # column
    state_col_info = {'c': {NEW_NAME: 'a', DATA_DESCR: 'new name'}}

    ds = _set_custom_footnotes(ds, state_col_info)
    assert ds.cols[0].footnotes[DATA_DESCR] == 'new name'
    assert ds.cols[1].footnotes[DATA_DESCR] == 'i will stay :) '


@patch('subprocess.run')
@patch('time.sleep')
def test_retry(sleep, run):
    """
    Test that we retry calling an API if it fails. We should retry several
    times before giving up.
    """
    run.stdout.return_value = ''

    _fetch_retry(State('TX', 'Texas', '48'))

    sleep.assert_called_with(_sleep_period(MAX_RETRY))
