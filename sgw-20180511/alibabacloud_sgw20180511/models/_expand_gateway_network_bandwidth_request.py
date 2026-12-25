# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ExpandGatewayNetworkBandwidthRequest(DaraModel):
    def __init__(
        self,
        gateway_id: str = None,
        new_network_bandwidth: int = None,
        security_token: str = None,
    ):
        # The ID of the gateway.
        # 
        # This parameter is required.
        self.gateway_id = gateway_id
        # The new network bandwidth. Unit: Mbit/s. Valid values: a value that is greater than the current bandwidth up to 200.
        # 
        # > - This parameter is required.
        # > - The peak bandwidth is for reference only and does not indicate a service level agreement (SLA). It specifies the upper limit of the bandwidth.
        self.new_network_bandwidth = new_network_bandwidth
        self.security_token = security_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.gateway_id is not None:
            result['GatewayId'] = self.gateway_id

        if self.new_network_bandwidth is not None:
            result['NewNetworkBandwidth'] = self.new_network_bandwidth

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GatewayId') is not None:
            self.gateway_id = m.get('GatewayId')

        if m.get('NewNetworkBandwidth') is not None:
            self.new_network_bandwidth = m.get('NewNetworkBandwidth')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        return self

