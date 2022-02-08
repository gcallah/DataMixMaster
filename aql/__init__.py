"""
Interface for aql package.

(Have yet to enforce this as the interface throughout the
project.)
"""


class FailedAPICallException(Exception):
    """
    If an AQL query cannot use the API response to create a
    DataSet, this exception is raised.
    """
    def __init__(self, message: str):
        self.message = message
