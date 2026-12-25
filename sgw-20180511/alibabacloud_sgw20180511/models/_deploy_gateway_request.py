# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeployGatewayRequest(DaraModel):
    def __init__(
        self,
        gateway_class: str = None,
        gateway_id: str = None,
        security_token: str = None,
    ):
        # The gateway class. Valid values:
        # 
        # - Basic
        # - Standard
        # - Enhanced
        # - Advanced
        self.gateway_class = gateway_class
        # The ID of the gateway.
        # 
        # This parameter is required.
        self.gateway_id = gateway_id
        self.security_token = security_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.gateway_class is not None:
            result['GatewayClass'] = self.gateway_class

        if self.gateway_id is not None:
            result['GatewayId'] = self.gateway_id

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GatewayClass') is not None:
            self.gateway_class = m.get('GatewayClass')

        if m.get('GatewayId') is not None:
            self.gateway_id = m.get('GatewayId')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        return self

