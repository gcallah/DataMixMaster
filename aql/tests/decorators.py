# Copyright © 2020 API MixMaster LLC. All rights reserved.

"""
Contains helpful, common test decorators.
"""

import os
import pytest

from dataset.api import MOCK_REQ

from api_server.api_endpoints import app


@pytest.fixture
def client():
    """
    This fixture allows us to call our app's endpoints as a client.
    """
    return app.test_client()


def force_external_calls(func):
    """
    Forces the use of external calls, regardless if whether the ENV vars say
    not to. Afterwards, restores the ENV vars to what they were before the
    test.
    """
    def wrapper(client):
        # save MOCK_REQ value so we can restore it after the test runs
        t = os.getenv(MOCK_REQ, "False")
        os.environ[MOCK_REQ] = "False"

        # run the function with
        func(client)

        # restore value from before the test
        os.environ[MOCK_REQ] = t

    return wrapper
