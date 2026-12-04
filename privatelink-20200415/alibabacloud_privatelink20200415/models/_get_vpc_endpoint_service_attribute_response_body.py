# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_privatelink20200415 import models as main_models
from darabonba.model import DaraModel

class GetVpcEndpointServiceAttributeResponseBody(DaraModel):
    def __init__(
        self,
        address_ip_version: str = None,
        auto_accept_enabled: bool = None,
        connect_bandwidth: int = None,
        create_time: str = None,
        max_bandwidth: int = None,
        min_bandwidth: int = None,
        payer: str = None,
        region_id: str = None,
        request_id: str = None,
        resource_group_id: str = None,
        service_business_status: str = None,
        service_description: str = None,
        service_domain: str = None,
        service_id: str = None,
        service_name: str = None,
        service_resource_type: str = None,
        service_status: str = None,
        service_support_ipv_6: bool = None,
        service_type: str = None,
        supported_region_set: List[main_models.GetVpcEndpointServiceAttributeResponseBodySupportedRegionSet] = None,
        zone_affinity_enabled: bool = None,
        zones: List[str] = None,
    ):
        # The IP version. Valid values:
        # 
        # - **IPv4**: IPv4.
        # - **DualStack**: Dual-stack.
        self.address_ip_version = address_ip_version
        # Specifies whether to automatically accept endpoint connections. Valid values:
        # 
        # - **true**: Automatically accepts endpoint connections.
        # 
        # - **false**: Does not automatically accept endpoint connections.
        self.auto_accept_enabled = auto_accept_enabled
        # The default connection bandwidth. Unit: Mbps. Valid values: **100 to 10240**.
        self.connect_bandwidth = connect_bandwidth
        # The time when the endpoint service was created. The time is displayed in UTC and follows the ISO 8601 standard in the YYYY-MM-DDTHH:mm:ssZ format.
        self.create_time = create_time
        # The maximum bandwidth of the endpoint connection. Unit: Mbps.
        self.max_bandwidth = max_bandwidth
        # The minimum bandwidth of the endpoint connection. Unit: Mbps.
        self.min_bandwidth = min_bandwidth
        # The payer. Valid values:
        # 
        # - **Endpoint**: The service consumer.
        # - **EndpointService**: The service provider.
        self.payer = payer
        # The region to which the endpoint service belongs.
        self.region_id = region_id
        # The request ID.
        self.request_id = request_id
        # The ID of the resource group.
        self.resource_group_id = resource_group_id
        # The business status of the endpoint service. Valid values:
        # 
        # - **Normal**: Normal.
        # 
        # - **FinancialLocked**: Locked due to overdue payments.
        self.service_business_status = service_business_status
        # The description of the endpoint service.
        self.service_description = service_description
        # The service domain name of the endpoint service.
        self.service_domain = service_domain
        # The ID of the endpoint service.
        self.service_id = service_id
        # The name of the endpoint service.
        self.service_name = service_name
        # The service resource type. Valid values:
        # 
        # - **slb**: The service resource type is Classic Load Balancer (CLB).
        # - **alb**: The service resource type is Application Load Balancer (ALB).
        # - **nlb**: The service resource type is Network Load Balancer (NLB).
        # - **gwlb**: The service resource type is Gateway Load Balancer (GWLB).
        self.service_resource_type = service_resource_type
        # The status of the endpoint service. Valid values:
        # 
        # - **Creating**: Creating.
        # 
        # - **Pending**: Updating.
        # 
        # - **Active**: Active.
        # 
        # - **Deleting**: Deleting.
        self.service_status = service_status
        # Specifies whether the endpoint service supports IPv6. Valid values:
        # 
        # - **true**: Yes.
        # - **false** (default): No.
        self.service_support_ipv_6 = service_support_ipv_6
        # The endpoint type. Valid values:
        # 
        # - **Interface**: Interface endpoint. You can add service resource types such as Classic Load Balancer (CLB), Application Load Balancer (ALB), and Network Load Balancer (NLB).
        # - **GatewayLoadBalancer**: Gateway Load Balancer endpoint (GWLBe). You can add Gateway Load Balancer (GWLB) as a service resource.
        self.service_type = service_type
        # The list of regions supported by the endpoint service. Service consumers can initiate endpoint connections from the regions in the list.
        self.supported_region_set = supported_region_set
        # Specifies whether zone affinity is enabled for the endpoint domain name. Valid values:
        # 
        # - **true** (default): Yes.
        # - **false**: No.
        self.zone_affinity_enabled = zone_affinity_enabled
        # The list of zones to which the service resources belong.
        self.zones = zones

    def validate(self):
        if self.supported_region_set:
            for v1 in self.supported_region_set:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.address_ip_version is not None:
            result['AddressIpVersion'] = self.address_ip_version

        if self.auto_accept_enabled is not None:
            result['AutoAcceptEnabled'] = self.auto_accept_enabled

        if self.connect_bandwidth is not None:
            result['ConnectBandwidth'] = self.connect_bandwidth

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.max_bandwidth is not None:
            result['MaxBandwidth'] = self.max_bandwidth

        if self.min_bandwidth is not None:
            result['MinBandwidth'] = self.min_bandwidth

        if self.payer is not None:
            result['Payer'] = self.payer

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.service_business_status is not None:
            result['ServiceBusinessStatus'] = self.service_business_status

        if self.service_description is not None:
            result['ServiceDescription'] = self.service_description

        if self.service_domain is not None:
            result['ServiceDomain'] = self.service_domain

        if self.service_id is not None:
            result['ServiceId'] = self.service_id

        if self.service_name is not None:
            result['ServiceName'] = self.service_name

        if self.service_resource_type is not None:
            result['ServiceResourceType'] = self.service_resource_type

        if self.service_status is not None:
            result['ServiceStatus'] = self.service_status

        if self.service_support_ipv_6 is not None:
            result['ServiceSupportIPv6'] = self.service_support_ipv_6

        if self.service_type is not None:
            result['ServiceType'] = self.service_type

        result['SupportedRegionSet'] = []
        if self.supported_region_set is not None:
            for k1 in self.supported_region_set:
                result['SupportedRegionSet'].append(k1.to_map() if k1 else None)

        if self.zone_affinity_enabled is not None:
            result['ZoneAffinityEnabled'] = self.zone_affinity_enabled

        if self.zones is not None:
            result['Zones'] = self.zones

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AddressIpVersion') is not None:
            self.address_ip_version = m.get('AddressIpVersion')

        if m.get('AutoAcceptEnabled') is not None:
            self.auto_accept_enabled = m.get('AutoAcceptEnabled')

        if m.get('ConnectBandwidth') is not None:
            self.connect_bandwidth = m.get('ConnectBandwidth')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('MaxBandwidth') is not None:
            self.max_bandwidth = m.get('MaxBandwidth')

        if m.get('MinBandwidth') is not None:
            self.min_bandwidth = m.get('MinBandwidth')

        if m.get('Payer') is not None:
            self.payer = m.get('Payer')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('ServiceBusinessStatus') is not None:
            self.service_business_status = m.get('ServiceBusinessStatus')

        if m.get('ServiceDescription') is not None:
            self.service_description = m.get('ServiceDescription')

        if m.get('ServiceDomain') is not None:
            self.service_domain = m.get('ServiceDomain')

        if m.get('ServiceId') is not None:
            self.service_id = m.get('ServiceId')

        if m.get('ServiceName') is not None:
            self.service_name = m.get('ServiceName')

        if m.get('ServiceResourceType') is not None:
            self.service_resource_type = m.get('ServiceResourceType')

        if m.get('ServiceStatus') is not None:
            self.service_status = m.get('ServiceStatus')

        if m.get('ServiceSupportIPv6') is not None:
            self.service_support_ipv_6 = m.get('ServiceSupportIPv6')

        if m.get('ServiceType') is not None:
            self.service_type = m.get('ServiceType')

        self.supported_region_set = []
        if m.get('SupportedRegionSet') is not None:
            for k1 in m.get('SupportedRegionSet'):
                temp_model = main_models.GetVpcEndpointServiceAttributeResponseBodySupportedRegionSet()
                self.supported_region_set.append(temp_model.from_map(k1))

        if m.get('ZoneAffinityEnabled') is not None:
            self.zone_affinity_enabled = m.get('ZoneAffinityEnabled')

        if m.get('Zones') is not None:
            self.zones = m.get('Zones')

        return self

class GetVpcEndpointServiceAttributeResponseBodySupportedRegionSet(DaraModel):
    def __init__(
        self,
        region_business_status: str = None,
        region_service_status: str = None,
        service_region_id: str = None,
        supported_region_id: str = None,
    ):
        # The business status of the region supported by the endpoint service. Valid values:
        # 
        # - **Normal**: Normal.
        # - **FinancialLocked**: Locked due to overdue payments.
        self.region_business_status = region_business_status
        # The status of the region supported by the endpoint service. Valid values:
        # 
        # - **Pending**: Updating.
        # - **Available**: Available.
        # - **Deleting**: Deleting.
        # - **Failed**: Failed.
        # - **Closed**: Closed.
        self.region_service_status = region_service_status
        # **[Deprecated]** This field is deprecated. To obtain the ID of the region supported by the endpoint service, refer to SupportedRegionId.
        self.service_region_id = service_region_id
        # The ID of the region supported by the endpoint service.
        self.supported_region_id = supported_region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.region_business_status is not None:
            result['RegionBusinessStatus'] = self.region_business_status

        if self.region_service_status is not None:
            result['RegionServiceStatus'] = self.region_service_status

        if self.service_region_id is not None:
            result['ServiceRegionId'] = self.service_region_id

        if self.supported_region_id is not None:
            result['SupportedRegionId'] = self.supported_region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RegionBusinessStatus') is not None:
            self.region_business_status = m.get('RegionBusinessStatus')

        if m.get('RegionServiceStatus') is not None:
            self.region_service_status = m.get('RegionServiceStatus')

        if m.get('ServiceRegionId') is not None:
            self.service_region_id = m.get('ServiceRegionId')

        if m.get('SupportedRegionId') is not None:
            self.supported_region_id = m.get('SupportedRegionId')

        return self

