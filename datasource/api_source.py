"""
This is our base class that describes API data sources.
"""

import data.apis as apis
import datasource.url_source as usrc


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
        self.col_hdr_path = kwargs.get(apis.COL_HDR_PATH, '')

    def to_json(self):
        jrep = super().to_json()
        jrep[apis.COL_HDR_PATH] = self.col_hdr_path
        return jrep

    def populate(self):
        """
        This is going to load from the actual API... down the road!
        """
        self.populated = True


def nb_interface():
    """
    This will help us set up an instance from a notebook.
    Could be used from the command line as well.
    """
    name = input('What is the name of this API? ')
    cat_code = input('What is the cat_code? (consult list of valid codes) ')
    stype = input('What is the stype? (consult list of valid stypes) ')
    url = input('What is the URL? (must be a valid URL) ')
    return ApiSource(name, cat_code, stype, url)


def main():
    api_src = nb_interface()
    print(api_src)


if __name__ == "__main__":
    main()
