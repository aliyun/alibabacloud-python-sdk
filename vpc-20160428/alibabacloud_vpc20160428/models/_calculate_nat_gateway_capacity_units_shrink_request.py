# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CalculateNatGatewayCapacityUnitsShrinkRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        dry_run: str = None,
        nat_gateway_capacity_shrink: str = None,
        nat_gateway_id: str = None,
        nat_gateway_performance_values_shrink: str = None,
        region_id: str = None,
    ):
        # The client token that is used to ensure the idempotence of the request. You can use the client to generate the token, but you must ensure that the token is unique among different requests. Note: If you do not specify this parameter, the system automatically uses the RequestId of the API request as the ClientToken. The RequestId of each API request may be different.
        self.client_token = client_token
        # Specifies whether to perform a dry run. Valid values:
        # - true: performs a dry run and will send the request without upgrading the Internet NAT gateway. The system checks whether your AccessKey pair is valid, the authorization of the Resource Access Management (RAM) user, and whether the required parameters are specified. If the request fails the dry run, the corresponding error is returned. If the request passes the dry run, the DryRunOperation error code is returned.
        # - false: sends a Normal request. If the request passes the check, a 2xx HTTP status code is returned and the Internet NAT gateway is upgraded.
        # Default value: false.
        self.dry_run = dry_run
        # The details of the resource reservation capacity units (CUs) to be calculated.
        self.nat_gateway_capacity_shrink = nat_gateway_capacity_shrink
        # The NAT gateway instance ID.
        self.nat_gateway_id = nat_gateway_id
        # The details of the resource reservation metrics to be calculated.
        self.nat_gateway_performance_values_shrink = nat_gateway_performance_values_shrink
        # The region ID.
        self.region_id = region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.nat_gateway_capacity_shrink is not None:
            result['NatGatewayCapacity'] = self.nat_gateway_capacity_shrink

        if self.nat_gateway_id is not None:
            result['NatGatewayId'] = self.nat_gateway_id

        if self.nat_gateway_performance_values_shrink is not None:
            result['NatGatewayPerformanceValues'] = self.nat_gateway_performance_values_shrink

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('NatGatewayCapacity') is not None:
            self.nat_gateway_capacity_shrink = m.get('NatGatewayCapacity')

        if m.get('NatGatewayId') is not None:
            self.nat_gateway_id = m.get('NatGatewayId')

        if m.get('NatGatewayPerformanceValues') is not None:
            self.nat_gateway_performance_values_shrink = m.get('NatGatewayPerformanceValues')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

