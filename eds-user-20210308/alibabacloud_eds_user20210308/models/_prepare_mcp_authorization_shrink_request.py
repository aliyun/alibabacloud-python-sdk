# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class PrepareMcpAuthorizationShrinkRequest(DaraModel):
    def __init__(
        self,
        business_channel: str = None,
        end_user_id: str = None,
        expiration: int = None,
        resource_shrink: str = None,
    ):
        # The business channel. Valid values: ENTERPRISE and BUSINESS. Default value: ENTERPRISE.
        self.business_channel = business_channel
        # The ID of the end user. If the user does not exist, automatic creation of a convenience account is performed.
        # 
        # This parameter is required.
        self.end_user_id = end_user_id
        # The validity period of the token, in seconds. Default value: 15552000 (180 days). Valid values: 1 to 15552000.
        self.expiration = expiration
        # The authorized resource. Currently, only a single cloud desktop pool (DESKTOP_GROUP) is supported.
        # 
        # This parameter is required.
        self.resource_shrink = resource_shrink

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

        if self.expiration is not None:
            result['Expiration'] = self.expiration

        if self.resource_shrink is not None:
            result['Resource'] = self.resource_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BusinessChannel') is not None:
            self.business_channel = m.get('BusinessChannel')

        if m.get('EndUserId') is not None:
            self.end_user_id = m.get('EndUserId')

        if m.get('Expiration') is not None:
            self.expiration = m.get('Expiration')

        if m.get('Resource') is not None:
            self.resource_shrink = m.get('Resource')

        return self

