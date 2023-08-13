"""
Extract data from a source.
"""

LEG_API = 'legacy_api'

SOURCE_TYPES = {
    LEG_API: 'Legacy API system',
}


def is_valid_method(method: str):
    return method in SOURCE_TYPES
