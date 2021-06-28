# Copyright © 2021 API MixMaster LLC. All rights reserved.
"""
Utils date and time formatting.

Attributes
----------
TYPE_TO_DATE_FORMAT : dict
    Dictionary mapping (dtype, period code) -> date format
    - dtype is a string
    - period code is a string such as "M" or "D"
    - date format is a strftime-formatted string
"""
from source.constants import (
    TIME_SERIES, DAY, BEG_MONTH, END_MONTH, QUARTER,
    BEG_YEAR, END_YEAR, WEEK
)

TYPE_TO_DATE_FORMAT = {
    (TIME_SERIES, DAY): '%Y-%m-%d',
    (TIME_SERIES, WEEK): '%Y-%m-%d',
    (TIME_SERIES, BEG_MONTH): '%Y-%m',
    (TIME_SERIES, END_MONTH): '%Y-%m',
    (TIME_SERIES, QUARTER): '%Y-%m',
    (TIME_SERIES, BEG_YEAR): '%Y',
    (TIME_SERIES, END_YEAR): '%Y'
}
