# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyGatewayRequest(DaraModel):
    def __init__(
        self,
        description: str = None,
        gateway_id: str = None,
        name: str = None,
        security_token: str = None,
    ):
        # The new description of the gateway. The description can be 0 to 255 characters in length.
        self.description = description
        # The ID of the gateway.
        # 
        # This parameter is required.
        self.gateway_id = gateway_id
        # The new name of the gateway. The name must be 1 to 60 characters in length. It can contain uppercase letters, lowercase letters, Chinese characters, digits, periods (.), underscores (_), or hyphens (-). The name must start with an uppercase letter, a lowercase letter, or a Chinese character.
        # 
        # This parameter is required.
        self.name = name
        self.security_token = security_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.gateway_id is not None:
            result['GatewayId'] = self.gateway_id

        if self.name is not None:
            result['Name'] = self.name

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('GatewayId') is not None:
            self.gateway_id = m.get('GatewayId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        return self

