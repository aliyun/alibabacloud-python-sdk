# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class RemoveCommonBandwidthPackageIpsRequest(DaraModel):
    def __init__(
        self,
        bandwidth_package_id: str = None,
        client_token: str = None,
        ip_instance_ids: List[str] = None,
        ip_type: str = None,
        region_id: str = None,
    ):
        # The ID of the Internet Shared Bandwidth instance from which you want to remove public IP addresses.
        # 
        # This parameter is required.
        self.bandwidth_package_id = bandwidth_package_id
        # The client token that is used to ensure idempotence. To retry a request, use the same ClientToken. To send a different request, use a different ClientToken.
        self.client_token = client_token
        # The list of IDs of the public IP resource instances to be removed. You can specify up to 10 IDs in each request, and all IDs must correspond to the same resource type specified by IpType.
        # 
        # This parameter is required.
        self.ip_instance_ids = ip_instance_ids
        # The type of the public IP resource to be removed. Valid values:
        # 
        # - EIP (default): elastic IP address.
        # - VpcIpv6: VPC IPv6 address.
        self.ip_type = ip_type
        # The region ID of the Internet Shared Bandwidth instance. You can call the DescribeRegions operation to query region IDs.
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
        if self.bandwidth_package_id is not None:
            result['BandwidthPackageId'] = self.bandwidth_package_id

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.ip_instance_ids is not None:
            result['IpInstanceIds'] = self.ip_instance_ids

        if self.ip_type is not None:
            result['IpType'] = self.ip_type

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BandwidthPackageId') is not None:
            self.bandwidth_package_id = m.get('BandwidthPackageId')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('IpInstanceIds') is not None:
            self.ip_instance_ids = m.get('IpInstanceIds')

        if m.get('IpType') is not None:
            self.ip_type = m.get('IpType')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

