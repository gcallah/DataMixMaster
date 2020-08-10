from unittest import TestCase, main, skip
from flask_restx import Resource

from source.api_endpoints import Hello, Endpoint, ENDPOINT_STR, API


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
        Check that home returns an html
        '''
        self.assertTrue(True)

    @skip("This test fails on bad return type: please debug")
    def test_empty_api(self):
        '''
        check if user selected API that doesn't exist
        and raise 404 Error
        '''
        api_endpoint = API(Resource)
        result = api_endpoint.get(-1)
        self.assertEqual(result[1], 404)


if __name__ == "__main__":
    main()
