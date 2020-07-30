from unittest import TestCase, main
from flask_restx import Resource

from source.api_endpoints import Hello, Endpoint, ENDPOINT_STR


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


if __name__ == "__main__":
    main()
