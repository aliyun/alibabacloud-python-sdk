# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class QueryGateVerifyBillingPublicRequest(DaraModel):
    def __init__(
        self,
        authentication_type: int = None,
        month: str = None,
        owner_id: int = None,
        resource_owner_account: str = None,
    ):
        # The authentication method. Valid values:
        # 
        # - **0**: Local phone number verification.
        # 
        # - **1**: One-click logon.
        # 
        # - **2**: All.
        # 
        # - **3**: Liveness verification.
        # 
        # - **4**: SMS verification.
        # 
        # This parameter is required.
        self.authentication_type = authentication_type
        # The billing month. The format is YYYYMM. Example: 202111.
        # 
        # This parameter is required.
        self.month = month
        self.owner_id = owner_id
        self.resource_owner_account = resource_owner_account

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.authentication_type is not None:
            result['AuthenticationType'] = self.authentication_type

        if self.month is not None:
            result['Month'] = self.month

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuthenticationType') is not None:
            self.authentication_type = m.get('AuthenticationType')

        if m.get('Month') is not None:
            self.month = m.get('Month')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        return self

