# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateGatewayRequest(DaraModel):
    def __init__(
        self,
        gateway_desc: str = None,
        gateway_name: str = None,
        region_id: str = None,
    ):
        # The description of the gateway, such as its purpose.
        self.gateway_desc = gateway_desc
        # The name of the gateway.
        # 
        # This parameter is required.
        self.gateway_name = gateway_name
        # The region where the new gateway is located.
        self.region_id = region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.gateway_desc is not None:
            result['GatewayDesc'] = self.gateway_desc

        if self.gateway_name is not None:
            result['GatewayName'] = self.gateway_name

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GatewayDesc') is not None:
            self.gateway_desc = m.get('GatewayDesc')

        if m.get('GatewayName') is not None:
            self.gateway_name = m.get('GatewayName')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

