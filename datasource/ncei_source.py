"""
This is our class that describes FRED data sources.
(FRED is the St. Louis Fed's data site.)
"""
import common.form_filler as ff
import data.cats as cats
import datasource.domain as dom
import datasource.stype as styp
import datasource.data_source as dsrc
import datasource.api_source as asrc
from datasource.data_source import CITE, CREATOR


# A bunch o' constants for NCEIS:
NCEI = 'NCEI'


class NCEISource(asrc.UrlSource):
    """
    Used for data sources from FRED.
    """
    def __init__(self, name, cat_code, stype,  # noqa CFQ002
                 domain=dsrc.DOM_DEFAULT, cite='', descr='', **kwargs):
        """
        Let's explicitly name (and require if no default) required
        fields, and use **kwargs for the rest.
        """
        super().__init__(name, cat_code, stype, url="?", **kwargs)


NCEI_FORM = (usrc.URL_COMMON_FLDS
             + [
                    {
                        ff.FLD_NM: CREATOR,
                        ff.DEFAULT: NCEI,
                    },
                    {
                        ff.FLD_NM: CITE,
                        ff.QSTN: 'How should we cite this API?',
                        ff.DEFAULT: 'NCEI Data Service'
                    },
               ])


def get_form_flds():
    return NCEI_FORM


def nb_interface():
    """
    This will help us set up an instance from a notebook.
    Could be used from the command line as well.
    """
    fld_vals = ff.form(NCEI_FORM)
    new_ncei = NCEISource(fld_vals['name'],
                          fld_vals['cat_code'],
                          fld_vals['stype'],
                          domain=fld_vals['domain'],
                          cite=fld_vals['cite'],
                          descr=fld_vals['descr'])
    print(new_ncei)
    y_n = input('If the data source looks OK, press "y".')
    if y_n == 'y':
        ret = new_ncei.to_db()
        print(f'Return of insert: {ret=}')


def main():
    ncei_src = nb_interface()
    print(ncei_src)


if __name__ == "__main__":
    main()
