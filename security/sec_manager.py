"""
Manager of security protocols.
Each protocol has a unique name.
Attempts to add a name a second time will fail with a ValueError.
"""

sec_manager = {}


class SecProtocol(object):
    pass


def get(name: str):
    return sec_manager.get(name, None)


def add(name, protocol):
    if name in sec_manager:
        raise ValueError(f"Can't add duplicate name to sec_manager: {name=}")
    if not isinstance(protocol, SecProtocol):
        raise TypeError(f'Invalid type for protocol: {type=}')
    sec_manager[name] = protocol


def delete(name):
    if name in sec_manager:
        del sec_manager[name]
