# Copyright © 2021 API MixMaster LLC. All rights reserved.

class AQLObj:
    """
    Base class for all executable AQL statements.
    """

    def __init__(self):
        pass

    def exec(self):
        raise NotImplementedError()
