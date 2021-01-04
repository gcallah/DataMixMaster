import json
from http.client import OK

from requests import Response


def custom_resp(json_resp: dict):
    """

    """
    resp = Response()
    resp.status_code = OK
    resp._content = bytes(json.dumps(json_resp), 'UTF-8')
    return resp
