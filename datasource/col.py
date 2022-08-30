
import json

# import common.log as lg
import datasource.domain as dom


# Col fields
NAME = 'name'
RENAME = 'rename'
DROP = 'drop'
COL_TYPE = 'type'
DOMAIN = 'domain'
FOOTNOTES = 'footnotes'
SOURCE = 'source'
LINK = 'link'
DATA_DESCR = 'Data Description'
DEF_DATA_DESCR = 'unmodified'

# Col types:
FLOAT64 = 'float64'
OBJECT = 'object'
PD_STRING = OBJECT
INT64 = 'int64'
PANDAS_INT64 = 'Int64'
UNKNOWN = None
# we'd like to replace `None` with its meaning here:
VALID_TYPES = [FLOAT64, OBJECT, INT64, PANDAS_INT64, UNKNOWN]
NUMERIC_TYPES = [FLOAT64, INT64, PANDAS_INT64]

# Domain info:
DEF_DOMAIN = dom.DEFAULT


def get_valid_types():
    return VALID_TYPES


def is_valid_type(candidate: str):
    return candidate in get_valid_types()


def is_numeric(candidate: str):
    return candidate in NUMERIC_TYPES


class Col(object):
    """
    Contains metadata about a DataSet's column.

    Attributes
    ----------
    name: str
        The column's name.
    col_type: str
        The column's data type. (e.g. 'float64', 'int64', 'obj', etc.)
    domain: str
        The column's domain, which is how is is dealt with when merging
        different time series.
    footnotes: dict
    """
    @classmethod
    def from_json(cls, json_dict):
        return cls(name=json_dict.get(NAME),
                   col_type=json_dict.get(COL_TYPE),
                   domain=json_dict.get(DOMAIN),
                   footnotes=json_dict.get(FOOTNOTES))

    def __init__(self,
                 name: str,
                 col_type: str = None,
                 domain=dom.DEFAULT,
                 footnotes: dict = None):
        self.name = name
        self.set_type(col_type)
        if isinstance(domain, str):
            self.domain = dom.Domain(domain)
        elif domain is None:
            self.domain = dom.Domain(dom.DEFAULT)
        else:
            self.domain = domain
        self.footnotes = footnotes if footnotes else dict()

    def __str__(self):
        return repr(self)

    def __repr__(self):
        return json.dumps(self.to_json(), indent=4)

    def __eq__(self, other):
        return all([self.name == other.name,
                    self.col_type == other.col_type,
                    self.domain == other.domain,
                    self.footnotes == other.footnotes])

    def __hash__(self):
        return hash(
            (self.name,
             self.col_type or "",
             self.domain or "",
             str(self.footnotes) or "")
        )

    def to_json(self) -> dict:
        return {NAME: self.get_name(),
                COL_TYPE: self.get_type(),
                DOMAIN: self.domain.to_json(),
                FOOTNOTES: self.footnotes}

    def copy(self):
        return Col(
            name=self.get_name(),
            col_type=self.get_type(),
            domain=self.domain,
            footnotes=self.footnotes.copy()
        )

    def get_name(self):
        return self.name

    def set_name(self, new_nm):
        if not isinstance(new_nm, str):
            raise TypeError(f'Bad type for new_nm: {type(new_nm)=}')
        self.name = new_nm

    def get_domain(self):
        return str(self.domain)

    def set_domain(self, domain: str):
        self.domain = dom.Domain(domain)

    def get_type(self):
        return self.col_type

    def set_type(self, col_type):
        if not is_valid_type(col_type):
            raise TypeError(f'Bad type for col.set_type: {type(col_type)=}')
        self.col_type = col_type

    def retype(self, new_type, dframe):
        """
        Unfortunately, for now, we need to pass in a dframe from above
        to do this!
        """
        print(f'In retype; {new_type=}, {dframe=}')
        self.set_type(new_type)
        if is_numeric(new_type):
            # this will fill in NaN where some entry is not numeric!
            print('In is_numeric block.')
            dframe.make_col_numeric(self.name)
        else:
            # we don't really change to non-numeric types, so for now,
            # just pass!
            pass
