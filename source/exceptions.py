# Copyright © 2020 API MixMaster LLC. All rights reserved.
"""
Contains all of our custom exceptions.
"""


class ExceptionWithMsg(Exception):
    """
    Exception class with message attribute.

    Helpful for logging or notifying the user when handling an error.

    Parameters
    ----------
    message : str
        The message text.
    """
    def __init__(self, message):
        self.message = message
        super().__init__(message)


class InactiveAPIException(ExceptionWithMsg):
    """
    Raised when an inactive API is called.
    """
    pass


class UnknownDataSetFormatException(ExceptionWithMsg):
    """
    Raised when a user requests that a DataSet
    be converted into an unknown format.
    """
    pass


class APINotFoundException(ExceptionWithMsg):
    """
    Raised when an API with the requested id is not in the DB.
    """
    pass


class DTypeMismatchError(ExceptionWithMsg):
    """
    Raised when the requests a join for two DataSets of incompatible data type.
    """
    pass


class STypeMismatchError(ExceptionWithMsg):
    """
    Raised when the requests a join for two DataSets of incompatible sub-type.
    """
    pass


class APIConfigurationException(ExceptionWithMsg):
    """
    Raised when the API configuration leads to some error.
    """
    pass


class JoinSpecificationException(ExceptionWithMsg):
    """
    Raised when the join specification leads to some error.
    """
    pass


class FetchDataRequestException(ExceptionWithMsg):
    """
    Raised when the client sent a bad request.
    """
    pass
