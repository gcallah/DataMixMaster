"""
This is our base class that describes API data sources.
"""

import data.apis as apis
import data.auth as auth
import datasource.url_source as usrc

API_KEY_FLD = 'api_key'

NO_PERMISSION = -5

# We will need to re-think this, but for now, to fill in something:
DEF_API_SUBSET = {'KouKou': 1, 'SFA': 1, 'Africa': 0, 'Test': 1}


class ApiSource(usrc.UrlSource):
    """
    Used for data sources that are APIs.
    """
    def __init__(self, name, cat_code, stype, url, cols={}, **kwargs):
        """
        Let's explicitly name (and require if no default) required
        fields, and use **kwargs for the rest.
        """
        super().__init__(name, cat_code, stype, url, cols=cols, **kwargs)
        self.active = True  # We assume we are adding an active API!

    def to_db(self, pass_phrase=None):
        """
        This is going to write this source to our db... down the road!
        """
        if auth.phrase_ok(type(self).__name__, pass_phrase):
            return apis.create_api(self.to_json())
        else:
            print('Returning no permission')
            return NO_PERMISSION

    def populate(self):
        """
        This is going to load from the actual API... down the road!
        """
        self.data = 'Something in the way she moves...'


def nb_interface():
    """
    This will help us set up an instance from a notebook.
    Could be used from the command line as well.
    """
    print('For optional fields just hit Enter if you do not want a value.')
    name = input('What is the name of this API? ')
    cat_code = input('What is the cat_code? (consult list of valid codes) ')
    stype = input('What is the stype? (consult list of valid stypes) ')
    url = input('What is the URL? (must be a valid URL) ')
    descr = input('Can you provide a richer description of this API? ')
    return ApiSource(name, cat_code, stype, url, descr=descr)


def main():
    api_src = nb_interface()
    print(api_src)


if __name__ == "__main__":
    main()
