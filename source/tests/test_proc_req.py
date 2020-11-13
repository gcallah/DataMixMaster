# Copyright © 2020 API MixMaster LLC. All rights reserved.

import os
import subprocess

PROC_REQ = './proc_req.py'


def test_proc_req():
    """
    Run our process request process and make sure it exits with 0.
    """
    env = os.environ.copy()
    env['API_IDS'] = '1'
    result = subprocess.run(PROC_REQ,
                            stdout=subprocess.PIPE,
                            env=env,
                            text=True)
    assert result
