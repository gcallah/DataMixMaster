"""
Loader for data that comes from user's files.
For now it is just a placeholder so we can call `load()`
and have nothing happen! (Unlike a URL loader!)
In the future, we might offer a 'reload file' capability.
"""


class FileLoader():
    """
    Data sources from files will HAVE-A FileLoader.
    """
    def __init__(self):
        pass

    def to_json(self):
        """
        Just record the type here.
        """
        return type(self).__name__

    def load(self):
        return 0  # for the present!
