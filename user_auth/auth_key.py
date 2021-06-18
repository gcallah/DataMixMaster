# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Authorization key methods.
"""
import uuid
from typing import Optional

from user_auth.models import User
from user_auth.password import validate_pw


def gen_auth_key(email: str, password: str) -> Optional[str]:
    """
    Generate a new API user auth key.
    """
    user = User.get(email)
    validate_pw(user, password)
    key = str(uuid.uuid4())
    user.key = key
    user.save()
    return key
