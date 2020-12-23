from typing import Optional


def is_true(s: Optional[str]):
    if not s:
        return False

    return s.lower() == 'true'
