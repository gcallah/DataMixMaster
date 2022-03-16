
"""
Converts an arbitrary object from our system to json.
Requirement: Any component that cannot natively be jsonified
             must have a `to_json()` method!
"""
import json


VALID_JSON_TYPES = [int, str, float, list, dict, bool]


def to_json(some_obj):
    flds = some_obj.__dict__
    jret = {}
    for fld_nm in flds:
        if flds[fld_nm] is None or type(flds[fld_nm]) in VALID_JSON_TYPES:
            jret[fld_nm] = flds[fld_nm]
        else:
            jret[fld_nm] = flds[fld_nm].to_json()
    return jret


class InnerObj():
    def __init__(self):
        self.name = 'Hello'
        self.num = 1

    def to_json(self):
        return to_json(self)


class TestObj():
    def __init__(self):
        self.name = 'Hello'
        self.num = 1
        self.truth = False
        self.rational = 3.14
        self.lstuff = [1, 2, 3, 4, 5]
        self.dstuff = {'a': 1, 'b': 2, 'c': 3}
        self.inner_obj = InnerObj()


def main():
    print(json.dumps(to_json(TestObj()), indent=4))


if __name__ == "__main__":
    main()
