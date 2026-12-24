# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyGatewayRequest(DaraModel):
    def __init__(
        self,
        gateway_desc: str = None,
        gateway_id: str = None,
        gateway_name: str = None,
    ):
        # The gateway description.
        self.gateway_desc = gateway_desc
        # The gateway ID.
        # 
        # This parameter is required.
        self.gateway_id = gateway_id
        # The gateway name.
        # 
        # This parameter is required.
        self.gateway_name = gateway_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.gateway_desc is not None:
            result['GatewayDesc'] = self.gateway_desc

        if self.gateway_id is not None:
            result['GatewayId'] = self.gateway_id

        if self.gateway_name is not None:
            result['GatewayName'] = self.gateway_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GatewayDesc') is not None:
            self.gateway_desc = m.get('GatewayDesc')

        if m.get('GatewayId') is not None:
            self.gateway_id = m.get('GatewayId')

        if m.get('GatewayName') is not None:
            self.gateway_name = m.get('GatewayName')

        return self

