# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AddZoneToVpcEndpointRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        dry_run: bool = None,
        endpoint_id: str = None,
        ipv_6address: str = None,
        region_id: str = None,
        v_switch_id: str = None,
        zone_id: str = None,
        ip: str = None,
    ):
        # The client token that is used to ensure the idempotence of the request.
        # 
        # You can use the client to generate the token, but you must make sure that the token is unique among different requests. The token can contain only ASCII characters.
        self.client_token = client_token
        # Specifies whether to perform a dry run. Valid values:
        # - **true**: performs a dry run without adding the zone. The system checks required parameters, request syntax, and service limits. If the request fails the dry run, the corresponding error is returned. If the request passes the dry run, the error code `DryRunOperation` is returned.
        # - **false** (default): performs a dry run and sends the request. If the request passes the dry run, an HTTP 2xx status code is returned and the operation is performed.
        self.dry_run = dry_run
        # The ID of the endpoint to which you want to add a zone.
        # 
        # This parameter is required.
        self.endpoint_id = endpoint_id
        # The IPv6 address of the endpoint elastic network interface (ENI) in the zone to add. You can specify an active IPv6 address in the vSwitch of the zone. The system automatically assigns an IPv6 address to the endpoint elastic network interface (ENI) from the network interface controller (NIC) if you do not specify one.
        self.ipv_6address = ipv_6address
        # The region ID of the endpoint to which you want to add a zone.
        # 
        # You can call [DescribeRegions](https://help.aliyun.com/document_detail/120468.html) to query the most recent region list.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The vSwitch in the zone to add. The system automatically creates an endpoint elastic network interface (ENI) in this vSwitch.
        # 
        # This parameter is required.
        self.v_switch_id = v_switch_id
        # The ID of the zone to add.
        # 
        # This parameter is required.
        self.zone_id = zone_id
        # The IP address of the endpoint elastic network interface (ENI) in the zone to add. You can specify an active IP address in the vSwitch of the zone. The system automatically assigns an IP address to the endpoint elastic network interface (ENI) from the network interface controller (NIC) if you do not specify one.
        self.ip = ip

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

        if self.endpoint_id is not None:
            result['EndpointId'] = self.endpoint_id

        if self.ipv_6address is not None:
            result['Ipv6Address'] = self.ipv_6address

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.v_switch_id is not None:
            result['VSwitchId'] = self.v_switch_id

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        if self.ip is not None:
            result['ip'] = self.ip

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('EndpointId') is not None:
            self.endpoint_id = m.get('EndpointId')

        if m.get('Ipv6Address') is not None:
            self.ipv_6address = m.get('Ipv6Address')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('VSwitchId') is not None:
            self.v_switch_id = m.get('VSwitchId')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        if m.get('ip') is not None:
            self.ip = m.get('ip')

        return self

