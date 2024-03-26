"""
Manager of security protocols.
Each protocol has a unique name.
Attempts to add a name a second time will fail with a ValueError.
"""

sec_manager = {}


class SecProtocol(object):
    def __init__(self, name, create=None, read=None, update=None, delete=None):
        self.name = name
        self.create = create
        self.read = read
        self.update = update
        self.delete = delete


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
    else:
        raise ValueError(f'Attempt to delete non-existent protocol: {name=}')
