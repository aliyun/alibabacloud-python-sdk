# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateVpcEndpointResponseBody(DaraModel):
    def __init__(
        self,
        address_ip_version: str = None,
        bandwidth: int = None,
        connection_status: str = None,
        create_time: str = None,
        cross_region_bandwidth: int = None,
        endpoint_business_status: str = None,
        endpoint_description: str = None,
        endpoint_domain: str = None,
        endpoint_id: str = None,
        endpoint_name: str = None,
        endpoint_status: str = None,
        request_id: str = None,
        service_id: str = None,
        service_name: str = None,
        service_region_id: str = None,
        vpc_id: str = None,
        zone_affinity_enabled: bool = None,
    ):
        # The IP version. Valid values:
        # 
        # - **IPv4**: IPv4 (default).
        # - **DualStack**: dual-stack.
        self.address_ip_version = address_ip_version
        # The connection bandwidth of the endpoint. Unit: Mbit/s.
        self.bandwidth = bandwidth
        # The endpoint connection status. Valid values:
        # 
        # - **Pending**: being modified.
        # 
        # - **Connecting**: being connected.
        # 
        # - **Connected**: connected.
        # 
        # - **Disconnecting**: being disconnected.
        # 
        # - **Disconnected**: disconnected.
        # 
        # - **Deleting**: being deleted.
        self.connection_status = connection_status
        # The time when the endpoint was created. The time follows the ISO 8601 standard in the YYYY-MM-DDTHH:mm:ssZ format. The time is displayed in UTC.
        self.create_time = create_time
        # The cross-region bandwidth of the endpoint. This parameter is returned only when the endpoint and the endpoint service are in different regions. Unit: Mbit/s.
        self.cross_region_bandwidth = cross_region_bandwidth
        # The business status of the endpoint. Valid values:
        # 
        # - **Normal**: Normal.
        # 
        # - **FinancialLocked**: Locked due to overdue payments.
        self.endpoint_business_status = endpoint_business_status
        # The description of the endpoint.
        self.endpoint_description = endpoint_description
        # The endpoint domain name.
        self.endpoint_domain = endpoint_domain
        # The endpoint ID.
        self.endpoint_id = endpoint_id
        # The name of the endpoint.
        self.endpoint_name = endpoint_name
        # The status of the endpoint. Valid values:
        # 
        # - **Creating**: being created.
        # 
        # - **Active**: available.
        # 
        # - **Pending**: being modified.
        # 
        # - **Deleting**: being deleted.
        self.endpoint_status = endpoint_status
        # The request ID.
        self.request_id = request_id
        # The ID of the endpoint service that is associated with the endpoint.
        self.service_id = service_id
        # The name of the endpoint service that is associated with the endpoint.
        self.service_name = service_name
        # The region ID of the endpoint service.
        self.service_region_id = service_region_id
        # The ID of the VPC to which the endpoint belongs.
        self.vpc_id = vpc_id
        # Indicates whether nearest access resolution is supported for the endpoint domain name of the connected service. Valid values:
        # 
        # - **true**: yes.
        # 
        # - **false**: no.
        self.zone_affinity_enabled = zone_affinity_enabled

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.address_ip_version is not None:
            result['AddressIpVersion'] = self.address_ip_version

        if self.bandwidth is not None:
            result['Bandwidth'] = self.bandwidth

        if self.connection_status is not None:
            result['ConnectionStatus'] = self.connection_status

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.cross_region_bandwidth is not None:
            result['CrossRegionBandwidth'] = self.cross_region_bandwidth

        if self.endpoint_business_status is not None:
            result['EndpointBusinessStatus'] = self.endpoint_business_status

        if self.endpoint_description is not None:
            result['EndpointDescription'] = self.endpoint_description

        if self.endpoint_domain is not None:
            result['EndpointDomain'] = self.endpoint_domain

        if self.endpoint_id is not None:
            result['EndpointId'] = self.endpoint_id

        if self.endpoint_name is not None:
            result['EndpointName'] = self.endpoint_name

        if self.endpoint_status is not None:
            result['EndpointStatus'] = self.endpoint_status

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.service_id is not None:
            result['ServiceId'] = self.service_id

        if self.service_name is not None:
            result['ServiceName'] = self.service_name

        if self.service_region_id is not None:
            result['ServiceRegionId'] = self.service_region_id

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        if self.zone_affinity_enabled is not None:
            result['ZoneAffinityEnabled'] = self.zone_affinity_enabled

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AddressIpVersion') is not None:
            self.address_ip_version = m.get('AddressIpVersion')

        if m.get('Bandwidth') is not None:
            self.bandwidth = m.get('Bandwidth')

        if m.get('ConnectionStatus') is not None:
            self.connection_status = m.get('ConnectionStatus')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('CrossRegionBandwidth') is not None:
            self.cross_region_bandwidth = m.get('CrossRegionBandwidth')

        if m.get('EndpointBusinessStatus') is not None:
            self.endpoint_business_status = m.get('EndpointBusinessStatus')

        if m.get('EndpointDescription') is not None:
            self.endpoint_description = m.get('EndpointDescription')

        if m.get('EndpointDomain') is not None:
            self.endpoint_domain = m.get('EndpointDomain')

        if m.get('EndpointId') is not None:
            self.endpoint_id = m.get('EndpointId')

        if m.get('EndpointName') is not None:
            self.endpoint_name = m.get('EndpointName')

        if m.get('EndpointStatus') is not None:
            self.endpoint_status = m.get('EndpointStatus')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('ServiceId') is not None:
            self.service_id = m.get('ServiceId')

        if m.get('ServiceName') is not None:
            self.service_name = m.get('ServiceName')

        if m.get('ServiceRegionId') is not None:
            self.service_region_id = m.get('ServiceRegionId')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        if m.get('ZoneAffinityEnabled') is not None:
            self.zone_affinity_enabled = m.get('ZoneAffinityEnabled')

        return self

