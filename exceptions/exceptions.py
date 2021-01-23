# Copyright © 2020 API MixMaster LLC. All rights reserved.
"""
Contains all of our custom exceptions.
"""
from http.client import FORBIDDEN, BAD_REQUEST, NOT_FOUND, \
    INTERNAL_SERVER_ERROR, METHOD_NOT_ALLOWED


class ExceptionWithCodeAndMsg(Exception):
    """
    Exception class with message attribute.

    Helpful for logging or notifying the user when handling an error.

    Parameters
    ----------
    message : str
        The message text.
    """
    def __init__(self, http_code, message):
        self.http_code = http_code
        self.message = message
        super().__init__(message)


class InactiveAPIException(ExceptionWithCodeAndMsg):
    """
    Raised when an inactive API is called.
    """
    def __init__(self, message):
        super().__init__(FORBIDDEN, message)


class UnknownDataSetFormatException(ExceptionWithCodeAndMsg):
    """
    Raised when a user requests that a DataSet
    be converted into an unknown format.
    """
    def __init__(self, message):
        super().__init__(BAD_REQUEST, message)


class APINotFoundException(ExceptionWithCodeAndMsg):
    """
    Raised when an API with the requested id is not in the DB.
    """
    def __init__(self, message):
        super().__init__(NOT_FOUND, message)


class DTypeMismatchError(ExceptionWithCodeAndMsg):
    """
    Raised when the requests a join for two DataSets of incompatible data type.
    """
    def __init__(self, message):
        super().__init__(FORBIDDEN, message)


class STypeMismatchError(ExceptionWithCodeAndMsg):
    """
    Raised when the requests a join for two DataSets of incompatible sub-type.
    """
    def __init__(self, message):
        super().__init__(FORBIDDEN, message)


class APIConfigurationException(ExceptionWithCodeAndMsg):
    """
    Raised when the API configuration leads to some error.
    """
    def __init__(self, message):
        super().__init__(INTERNAL_SERVER_ERROR, message)


class MethodNotAllowed(ExceptionWithCodeAndMsg):
    """
    Raised when the API configuration leads to some error.
    """
    def __init__(self, message):
        super().__init__(METHOD_NOT_ALLOWED, message)


class FetchDataRequestException(ExceptionWithCodeAndMsg):
    """
    Raised when the client sent a bad request.
    """
    def __init__(self, message):
        super().__init__(INTERNAL_SERVER_ERROR, message)


class FileNotFoundErrorWithMsg(ExceptionWithCodeAndMsg):
    """
    Raised when a file is not found.
    """
    def __init__(self, message):
        super().__init__(BAD_REQUEST, message)


class SubprocessException(ExceptionWithCodeAndMsg):
    """
    Used when subprocess returns an unsuccessful status code.
    """
    def __init__(self, http_code, message):
        super().__init__(http_code, message)


class UnknownSubprocessException(ExceptionWithCodeAndMsg):
    """
    Used when subprocess does not return a status code.
    """
    def __init__(self, message):
        super().__init__(BAD_REQUEST, message)


class BadQueryException(ExceptionWithCodeAndMsg):
    """
    Raised when we try to process a bad AQL query.
    """
    def __init__(self, message):
        super().__init__(BAD_REQUEST, message)
