ED = 'ED'
EDITOR = 'Editor'
RE = 'RE'
REFEREE = 'Referee'
AU = 'AU'
AUTHOR = 'Author'
ROLES = 'roles'

TEST_ROLE = ED

ROLE_MAP = {
    AU: AUTHOR,
    ED: EDITOR,
    RE: REFEREE,
}


VALID_ROLES = list(ROLE_MAP.keys())


def get_valid_roles() -> list:
    """
    So others can discover what they can use as roles.
    """
    return VALID_ROLES


def is_valid(candidate: str) -> bool:
    """
    Check a candidate role to see if it's valid.
    """
    return candidate in VALID_ROLES


def get_choices():
    return ROLE_MAP
