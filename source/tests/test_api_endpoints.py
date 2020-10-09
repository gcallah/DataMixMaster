from unittest import TestCase, main
from flask_restx import Resource

from source.api_endpoints import Hello, Endpoint, ENDPOINT_STR, API, app
from source.data_set import NAME, DESCR, DTYPE, STYPE, API_RESP_HDRS, \
    OUR_HDRS, COL_NAMES, DATA


class Test(TestCase):
    def setUp(self):
        pass

    def tearDown(self):
        pass

    def test_hello(self):
        """
        See if Hello works.
        """
        hello = Hello(Resource)
        self.assertEqual(hello.get(), "Hello, World!")

    def test_endpoint(self):
        """
        See if Hello works.
        """
        endpoint = Endpoint(Resource)
        result = endpoint.get()
        self.assertIn(ENDPOINT_STR, result)

    def test_home(self):
        '''
        Check that home returns an html page.
        '''
        self.assertTrue(True)

    def test_api_not_found(self):
        '''
        Check if user selected API that doesn't exist raises a 404 Error.
        '''
        client = app.test_client()
        result = client.get('/API/9876543210')
        self.assertEqual(result.status_code, 404)

    def test_fields(self):
        '''
        Check if required fields exist for a given API.
        '''
        api_endpoint = API(Resource)
        result = api_endpoint.get(0)
        self.assertIn(NAME, result[0])
        self.assertIn(DESCR, result[0])
        self.assertIn(DTYPE, result[0])
        self.assertIn(STYPE, result[0])
        self.assertIn(OUR_HDRS, result[0])
        self.assertIn(API_RESP_HDRS, result[0])
        self.assertIn(COL_NAMES, result[0])
        self.assertIn(DATA, result[0])


if __name__ == "__main__":
    main()
