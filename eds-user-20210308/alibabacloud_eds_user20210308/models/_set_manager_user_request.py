# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SetManagerUserRequest(DaraModel):
    def __init__(
        self,
        business_channel: str = None,
        end_user_id: str = None,
        is_tenant_manager: bool = None,
    ):
        # The channel.
        self.business_channel = business_channel
        # The username of the convenience account.
        # 
        # This parameter is required.
        self.end_user_id = end_user_id
        # Specifies whether to set the user as a tenant administrator.
        self.is_tenant_manager = is_tenant_manager

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.business_channel is not None:
            result['BusinessChannel'] = self.business_channel

        if self.end_user_id is not None:
            result['EndUserId'] = self.end_user_id

        if self.is_tenant_manager is not None:
            result['IsTenantManager'] = self.is_tenant_manager

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BusinessChannel') is not None:
            self.business_channel = m.get('BusinessChannel')

        if m.get('EndUserId') is not None:
            self.end_user_id = m.get('EndUserId')

        if m.get('IsTenantManager') is not None:
            self.is_tenant_manager = m.get('IsTenantManager')

        return self

