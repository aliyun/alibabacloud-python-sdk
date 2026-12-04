# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_privatelink20200415 import models as main_models
from darabonba.model import DaraModel

class CreateVpcEndpointRequest(DaraModel):
    def __init__(
        self,
        address_ip_version: str = None,
        client_token: str = None,
        cross_region_bandwidth: int = None,
        dry_run: bool = None,
        endpoint_description: str = None,
        endpoint_name: str = None,
        endpoint_type: str = None,
        policy_document: str = None,
        protected_enabled: bool = None,
        region_id: str = None,
        resource_group_id: str = None,
        security_group_id: List[str] = None,
        service_id: str = None,
        service_name: str = None,
        service_region_id: str = None,
        tag: List[main_models.CreateVpcEndpointRequestTag] = None,
        vpc_id: str = None,
        zone: List[main_models.CreateVpcEndpointRequestZone] = None,
        zone_affinity_enabled: bool = None,
        zone_private_ip_address_count: int = None,
    ):
        # The IP version. Valid values:
        # 
        # - **IPv4**: IPv4 (default).
        # - **DualStack**: dual-stack.
        # > For an endpoint to support dual-stack, both the associated endpoint service and the VPC where the endpoint resides must support dual-stack.
        self.address_ip_version = address_ip_version
        # The client token that is used to ensure the idempotence of the request.
        # 
        # You can generate the parameter value from your client to ensure that the value is unique across different requests. The **ClientToken** parameter supports only ASCII characters.
        self.client_token = client_token
        # The cross-region bandwidth. This parameter is required only when the endpoint and the endpoint service are in different regions. Unit: Mbit/s. Valid values:
        # 
        # - **Default value**: 1000 for cross-region connections within the Chinese mainland, and 100 for other scenarios.
        # - **Minimum value**: 100.
        # - **Maximum value**: Subject to the quota of the current account. For more information, see the [Quotas and limits](https://www.alibabacloud.com/help/en/privatelink/quotas-and-limits) section.
        # > To specify this parameter, make sure that you are creating a cross-region endpoint.
        self.cross_region_bandwidth = cross_region_bandwidth
        # Specifies whether to perform a dry run on the request. Valid values:
        # - **true**: The system performs a dry run and does not create an endpoint. The system checks whether required parameters are specified, the request format, and service limits. If the request fails the dry run, the corresponding error is returned. If the request passes the dry run, the `DryRunOperation` error code is returned.
        # - **false** (default): The system sends a normal request. If the request passes the dry run, the system returns an HTTP 2xx status code and performs the operation.
        self.dry_run = dry_run
        # The description of the endpoint.
        # 
        # The description must be 2 to 256 characters in length, and cannot start with `http://` or `https://`.
        self.endpoint_description = endpoint_description
        # The name of the endpoint.
        # 
        # The name must be 2 to 128 characters in length, and must start with a letter or a Chinese character. It can contain digits, hyphens (-), and underscores (_).
        self.endpoint_name = endpoint_name
        # The endpoint type. Valid values:
        # 
        # - **Interface**: interface endpoint. You can add service resources of the Application Load Balancer (ALB), Classic Load Balancer (CLB), and Network Load Balancer (NLB) EPS resource types.
        # 
        # - **Reverse**: reverse endpoint. You can add a VPC NAT gateway as a service resource.
        # - **GatewayLoadBalancer**: Gateway Load Balancer endpoint (GWLBe). You can add a Gateway Load Balancer (GWLB) as a service resource.
        # 
        # > Reverse endpoints are supported only for services provided by Alibaba Cloud and ecosystem partners. By default, you cannot create reverse endpoints yourself. To create a reverse endpoint, contact your account manager.
        self.endpoint_type = endpoint_type
        # The Resource Access Management (RAM) access policy. For more information about access policy definitions, see [Basic elements of an access policy](https://help.aliyun.com/document_detail/93738.html).
        self.policy_document = policy_document
        # Specifies whether to enable managed protection. This parameter takes effect only for Security Token Service (STS) calls. Valid values:
        #  
        # - **true**: Enabled. After managed protection is enabled, only the user who created the endpoint can modify or delete the endpoint by using STS.
        # - **false** (default): Disabled.
        self.protected_enabled = protected_enabled
        # The region ID of the endpoint.
        # 
        # You can call the [DescribeRegions](https://help.aliyun.com/document_detail/120468.html) operation to query region IDs.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The resource group ID.
        self.resource_group_id = resource_group_id
        # The list of security groups associated with the endpoint elastic network interface (ENI).
        self.security_group_id = security_group_id
        # The endpoint service that is associated with the endpoint.
        self.service_id = service_id
        # The name of the endpoint service that is associated with the endpoint.
        self.service_name = service_name
        # The region ID of the endpoint service. The default value is the current region, which is the region where you create an endpoint.
        self.service_region_id = service_region_id
        # The list of tags.
        self.tag = tag
        # The VPC to which the endpoint belongs.
        # 
        # This parameter is required.
        self.vpc_id = vpc_id
        # The list of endpoint zones. The specified zones must be supported by the endpoint service. Otherwise, the EndpointServiceNotSupportedZone error is returned.
        self.zone = zone
        # Specifies whether to support nearest resolution for the endpoint domain name of the connected service. Valid values:
        # 
        # - **true**: Yes.
        # - **false** (default): No.
        self.zone_affinity_enabled = zone_affinity_enabled
        # The number of private IP addresses for the elastic network interface (ENI) in each zone. Valid value: **1**.
        self.zone_private_ip_address_count = zone_private_ip_address_count

    def validate(self):
        if self.tag:
            for v1 in self.tag:
                 if v1:
                    v1.validate()
        if self.zone:
            for v1 in self.zone:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.address_ip_version is not None:
            result['AddressIpVersion'] = self.address_ip_version

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.cross_region_bandwidth is not None:
            result['CrossRegionBandwidth'] = self.cross_region_bandwidth

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.endpoint_description is not None:
            result['EndpointDescription'] = self.endpoint_description

        if self.endpoint_name is not None:
            result['EndpointName'] = self.endpoint_name

        if self.endpoint_type is not None:
            result['EndpointType'] = self.endpoint_type

        if self.policy_document is not None:
            result['PolicyDocument'] = self.policy_document

        if self.protected_enabled is not None:
            result['ProtectedEnabled'] = self.protected_enabled

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.security_group_id is not None:
            result['SecurityGroupId'] = self.security_group_id

        if self.service_id is not None:
            result['ServiceId'] = self.service_id

        if self.service_name is not None:
            result['ServiceName'] = self.service_name

        if self.service_region_id is not None:
            result['ServiceRegionId'] = self.service_region_id

        result['Tag'] = []
        if self.tag is not None:
            for k1 in self.tag:
                result['Tag'].append(k1.to_map() if k1 else None)

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        result['Zone'] = []
        if self.zone is not None:
            for k1 in self.zone:
                result['Zone'].append(k1.to_map() if k1 else None)

        if self.zone_affinity_enabled is not None:
            result['ZoneAffinityEnabled'] = self.zone_affinity_enabled

        if self.zone_private_ip_address_count is not None:
            result['ZonePrivateIpAddressCount'] = self.zone_private_ip_address_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AddressIpVersion') is not None:
            self.address_ip_version = m.get('AddressIpVersion')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('CrossRegionBandwidth') is not None:
            self.cross_region_bandwidth = m.get('CrossRegionBandwidth')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('EndpointDescription') is not None:
            self.endpoint_description = m.get('EndpointDescription')

        if m.get('EndpointName') is not None:
            self.endpoint_name = m.get('EndpointName')

        if m.get('EndpointType') is not None:
            self.endpoint_type = m.get('EndpointType')

        if m.get('PolicyDocument') is not None:
            self.policy_document = m.get('PolicyDocument')

        if m.get('ProtectedEnabled') is not None:
            self.protected_enabled = m.get('ProtectedEnabled')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('SecurityGroupId') is not None:
            self.security_group_id = m.get('SecurityGroupId')

        if m.get('ServiceId') is not None:
            self.service_id = m.get('ServiceId')

        if m.get('ServiceName') is not None:
            self.service_name = m.get('ServiceName')

        if m.get('ServiceRegionId') is not None:
            self.service_region_id = m.get('ServiceRegionId')

        self.tag = []
        if m.get('Tag') is not None:
            for k1 in m.get('Tag'):
                temp_model = main_models.CreateVpcEndpointRequestTag()
                self.tag.append(temp_model.from_map(k1))

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        self.zone = []
        if m.get('Zone') is not None:
            for k1 in m.get('Zone'):
                temp_model = main_models.CreateVpcEndpointRequestZone()
                self.zone.append(temp_model.from_map(k1))

        if m.get('ZoneAffinityEnabled') is not None:
            self.zone_affinity_enabled = m.get('ZoneAffinityEnabled')

        if m.get('ZonePrivateIpAddressCount') is not None:
            self.zone_private_ip_address_count = m.get('ZonePrivateIpAddressCount')

        return self

class CreateVpcEndpointRequestZone(DaraModel):
    def __init__(
        self,
        ipv_6address: str = None,
        v_switch_id: str = None,
        zone_id: str = None,
        ip: str = None,
    ):
        # The IPv6 address of the endpoint elastic network interface (ENI) in the specified endpoint zone.
        # > You can specify this parameter only when the AddressIpVersion property is set to DualStack.
        self.ipv_6address = ipv_6address
        # The vSwitch in which you create an endpoint elastic network interface (ENI) in the zone.
        # You can configure settings for up to 10 vSwitches.
        self.v_switch_id = v_switch_id
        # The zone of the endpoint.
        # 
        # You can specify up to 10 zones.
        self.zone_id = zone_id
        # The IPv4 address of the endpoint elastic network interface (ENI) in the specified endpoint zone.
        self.ip = ip

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ipv_6address is not None:
            result['Ipv6Address'] = self.ipv_6address

        if self.v_switch_id is not None:
            result['VSwitchId'] = self.v_switch_id

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        if self.ip is not None:
            result['ip'] = self.ip

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Ipv6Address') is not None:
            self.ipv_6address = m.get('Ipv6Address')

        if m.get('VSwitchId') is not None:
            self.v_switch_id = m.get('VSwitchId')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        if m.get('ip') is not None:
            self.ip = m.get('ip')

        return self



class CreateVpcEndpointRequestTag(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The tag key.
        self.key = key
        # The tag value.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

