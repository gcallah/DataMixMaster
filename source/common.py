"""
Constants that are used throughout the program.

Attributes
----------
TIME_SERIES : str
    A dtype.
GEOGRAPHIC : str
    A dtype.
AGE : str
    A dtype.

DAILY : str
    A time series stype.
MONTHLY : str
    A time series stype.
YEARLY : str
    A time series stype.
POSTAL_CODE : str
    A geographic stype. Also the standard primary key name for postal codes.
DATE : str
    The standard primary key name for yearly, monthly, and daily time series.

TYPE_TO_PRIMARY_KEY : dict
    Maps a (dtype, stype) tuple to the standard primary key name
    for that dtype and stype
"""

# dtypes
TIME_SERIES = 'time series'
GEOGRAPHIC = 'geographic'
AGE = 'age'

# stypes
DAILY = 'D'
MONTHLY = 'M'
YEARLY = 'Y'
POSTAL_CODE = 'postal code'

# primary key names
DATE = 'date'

#: a dict mapping (dtype, stype) to the standard API primary key name
#   for that dtype and stype
TYPE_TO_PRIMARY_KEY = {
    (TIME_SERIES, DAILY): DATE,
    (TIME_SERIES, MONTHLY): DATE,
    (TIME_SERIES, YEARLY): DATE,
    (GEOGRAPHIC, POSTAL_CODE): POSTAL_CODE,
    (AGE, YEARLY): AGE
}
