"""
This is our abstract class that describes the base interface
for all data sources.
"""

import datasource.url_source as usrc


def nb_interface():
    """
    This will help us set up an instance from a notebook.
    Could be used from the command line as well.
    """
    pass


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

    def populate(self):
        """
        This is going to load from the actual API... down the road!
        """
        self.populated = True


def main():
    api_src = nb_interface()
    print(api_src)
