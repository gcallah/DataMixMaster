# Copyright © 2020 API MixMaster LLC. All rights reserved.
"""
Contains all of our custom exceptions.
"""
from http.client import (
    FORBIDDEN, BAD_REQUEST, NOT_FOUND,
    INTERNAL_SERVER_ERROR, METHOD_NOT_ALLOWED, CONFLICT, UNAUTHORIZED
)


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


class InactiveAPIError(ExceptionWithCodeAndMsg):
    """
    Raised when an inactive API is called.
    """
    def __init__(self, message):
        super().__init__(FORBIDDEN, message)


class UnknownDataSetFormatError(ExceptionWithCodeAndMsg):
    """
    Raised when a user requests that a DataSet
    be converted into an unknown format.
    """
    def __init__(self, message):
        super().__init__(BAD_REQUEST, message)


class APINotFoundError(ExceptionWithCodeAndMsg):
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


class APIConfigurationError(ExceptionWithCodeAndMsg):
    """
    Raised when the API configuration leads to some error.
    """
    def __init__(self, message):
        super().__init__(INTERNAL_SERVER_ERROR, message)


class MethodNotAllowedError(ExceptionWithCodeAndMsg):
    """
    Raised when the API configuration leads to some error.
    """
    def __init__(self, message):
        super().__init__(METHOD_NOT_ALLOWED, message)


class FetchDataRequestError(ExceptionWithCodeAndMsg):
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


class SubprocessError(ExceptionWithCodeAndMsg):
    """
    Used when subprocess returns an unsuccessful status code.
    """
    def __init__(self, http_code, message):
        super().__init__(http_code, message)


class UnknownSubprocessError(ExceptionWithCodeAndMsg):
    """
    Used when subprocess does not return a status code.
    """
    def __init__(self, message):
        super().__init__(BAD_REQUEST, message)


class BadQueryError(ExceptionWithCodeAndMsg):
    """
    Raised when we try to process a bad AQL query.
    """
    def __init__(self, message):
        super().__init__(BAD_REQUEST, message)


class UnknownPostFilterKind(ExceptionWithCodeAndMsg):
    """
    Raised there's a request to filter a post-join dataset using an unknown
    filter kind.
    """
    def __init__(self, message):
        super().__init__(BAD_REQUEST, message)


class InvalidSignupException(ExceptionWithCodeAndMsg):
    """
    Raised if the user tries to signup with incomplete or bad information.
    """
    def __init__(self, message):
        super().__init__(BAD_REQUEST, message)


class UserAlreadyExists(ExceptionWithCodeAndMsg):
    """
    Raised if client tries to sign-up a user that already exists.
    """
    def __init__(self, message):
        super().__init__(CONFLICT, message)


class NoSuchUser(ExceptionWithCodeAndMsg):
    """
    Raised if client tries to login as a user who doesn't exist.
    """
    def __init__(self, message):
        super().__init__(UNAUTHORIZED, message)


class InvalidPassword(ExceptionWithCodeAndMsg):
    """
    Raised if client tries to login with an invalid password.
    """
    def __init__(self, message):
        super().__init__(UNAUTHORIZED, message)


class Unauthorized(ExceptionWithCodeAndMsg):
    """
    Raised if client either provides an invalid authorization key for fails
    to provide one at all.
    """
    def __init__(self, message):
        super().__init__(UNAUTHORIZED, message)
