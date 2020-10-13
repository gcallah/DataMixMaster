"""
This module contains all of our custom exceptions.
"""


class ExceptionWithMsg(Exception):
    def __init__(self, message):
        self.message = message
        super().__init__(message)


class InactiveAPIException(ExceptionWithMsg):
    pass


class UnknownDataSetFormatException(ExceptionWithMsg):
    pass


class APINotFoundException(ExceptionWithMsg):
    pass


class DTypeMismatchError(ExceptionWithMsg):
    pass


class STypeMismatchError(ExceptionWithMsg):
    pass


class APIConfigurationException(ExceptionWithMsg):
    pass
