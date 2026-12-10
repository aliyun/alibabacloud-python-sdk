# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetVerificationInfoRequest(DaraModel):
    def __init__(
        self,
        user_principal_name: str = None,
    ):
        # The logon name of the Resource Access Management (RAM) user.
        # 
        # This parameter is required. If you do not specify this parameter, the call fails and returns the error code `InvalidParameter.UserPrincipalName` (400).
        self.user_principal_name = user_principal_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.user_principal_name is not None:
            result['UserPrincipalName'] = self.user_principal_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('UserPrincipalName') is not None:
            self.user_principal_name = m.get('UserPrincipalName')

        return self

