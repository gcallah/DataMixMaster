"""
Common functions for API handling.
"""
GET_FROM_JSON = ['POST', 'PUT', 'PATCH']


def get_args(request) -> dict:
    """
    Gets the relevant args from the request.
    If the request method is GET, we get the args from the url parameters.
    If the request method is POST, we get the args from the request body.
    """
    if request.method == 'GET':
        args = request.args.to_dict()
    elif request.method in GET_FROM_JSON:
        args = request.json
    else:
        raise TypeError(f"Method {request.method} not allowed.")
    return args
