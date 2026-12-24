# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteGatewayInstanceRequest(DaraModel):
    def __init__(
        self,
        gateway_id: str = None,
        gateway_instance_id: str = None,
        region_id: str = None,
    ):
        # The gateway ID.
        # 
        # This parameter is required.
        self.gateway_id = gateway_id
        # The gateway node ID.
        # 
        # This parameter is required.
        self.gateway_instance_id = gateway_instance_id
        # The region where the gateway is located.
        # 
        # This parameter is required.
        self.region_id = region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.gateway_id is not None:
            result['GatewayId'] = self.gateway_id

        if self.gateway_instance_id is not None:
            result['GatewayInstanceId'] = self.gateway_instance_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GatewayId') is not None:
            self.gateway_id = m.get('GatewayId')

        if m.get('GatewayInstanceId') is not None:
            self.gateway_instance_id = m.get('GatewayInstanceId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

