
"""
Do we really need this client fixture? Should we just use app.test_client()?
"""
import pytest
from api_server.api_endpoints import app


@pytest.fixture
def client():
    """
    This fixture allows us to call our app's endpoints as a client.
    """
    return app.test_client()


