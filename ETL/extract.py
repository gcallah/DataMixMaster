"""
Extract data from a source.
"""

LEG_API = 'legacy_api'

SOURCE_TYPES = {
    LEG_API: 'Legacy API system',
}


def is_valid_type(src_type: str):
    return src_type in SOURCE_TYPES
