# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyGatewayClassRequest(DaraModel):
    def __init__(
        self,
        gateway_class: str = None,
        gateway_id: str = None,
        security_token: str = None,
    ):
        # The target specification for the gateway upgrade. You can call the DescribeGatewayModificationClasses operation to query the specifications to which the gateway can be upgraded. Valid values:
        # 
        # - Basic: Basic.
        # 
        # - Standard: Standard.
        # 
        # - Enhanced: Enhanced.
        # 
        # - Advanced: Advanced.
        # 
        # This parameter is required.
        self.gateway_class = gateway_class
        # The gateway ID.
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

