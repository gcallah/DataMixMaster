"""
Common functions for API handling.
"""
from exceptions.exceptions import MethodNotAllowedError


def get_args(request) -> dict:
    """
    Gets the relevant args from the request.
    If the request method is GET, we get the args from the url parameters.
    If the request method is POST, we get the args from the request body.
    I think we should handle PUT as we do POST!
    """
    if request.method == 'GET':
        args = request.args.to_dict()
    elif request.method == 'POST':
        args = request.json
    else:
        raise MethodNotAllowedError(f"Method {request.method} not allowed.")
    return args
