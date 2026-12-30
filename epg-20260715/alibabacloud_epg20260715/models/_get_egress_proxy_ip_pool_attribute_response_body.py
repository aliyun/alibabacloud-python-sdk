# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_epg20260715 import models as main_models
from darabonba.model import DaraModel

class GetEgressProxyIpPoolAttributeResponseBody(DaraModel):
    def __init__(
        self,
        address_type: str = None,
        create_time: str = None,
        description: str = None,
        egress_proxy_gateway_id: str = None,
        egress_proxy_ip_pool_id: str = None,
        egress_proxy_ip_pool_name: str = None,
        hash_factor: str = None,
        hash_header_name: str = None,
        request_id: str = None,
        scheduler: str = None,
        status: str = None,
        tags: List[main_models.GetEgressProxyIpPoolAttributeResponseBodyTags] = None,
        zone_mappings: List[main_models.GetEgressProxyIpPoolAttributeResponseBodyZoneMappings] = None,
    ):
        # The address type of the egress proxy IP pool. Valid values:
        # 
        # - **Intranet**: private IP address. Only private IPv4 addresses (PrivateIpv4Address) within a vSwitch can be added.
        # 
        # - **Internet**: public IP address. Only elastic IP addresses (EipAllocationId) can be added.
        self.address_type = address_type
        # The time when the egress proxy IP pool was created. The time is displayed in UTC in the `YYYY-MM-DDThh:mm:ssZ` format.
        self.create_time = create_time
        # The description of the egress proxy IP pool. The description must be 2 to 256 characters in length and can contain Chinese characters and letters. It can also contain digits, commas (,), periods (.), semicolons (;), forward slashes (/), at signs (@), underscores (_), and hyphens (-).
        self.description = description
        # The ID of the egress proxy gateway to which the egress proxy IP pool belongs.
        self.egress_proxy_gateway_id = egress_proxy_gateway_id
        # The ID of the egress proxy IP pool.
        self.egress_proxy_ip_pool_id = egress_proxy_ip_pool_id
        # The name of the egress proxy IP pool. The name must be 2 to 128 characters in length, and must start with a letter or a Chinese character. It can contain digits, periods (.), underscores (_), and hyphens (-).
        self.egress_proxy_ip_pool_name = egress_proxy_ip_pool_name
        # The hash factor used for consistent hashing scheduling. This parameter is returned only when the Scheduler parameter is set to ConsistentHash. Valid values:
        # 
        # - **SourceIP**: source IP address.
        # 
        # - **FiveTuple**: 5-tuple.
        # 
        # - **HttpHeader**: HTTP request header.
        self.hash_factor = hash_factor
        # The name of the custom hash request header. This parameter is returned only when the HashFactor parameter is set to HttpHeader.
        self.hash_header_name = hash_header_name
        # The request ID.
        self.request_id = request_id
        # The scheduling algorithm for egress IP addresses, which determines how an egress IP address is selected from the IP pool. Valid values:
        # 
        # - **Random**: random scheduling.
        # 
        # - **ConsistentHash**: consistent hashing. If this value is used, the hash factor HashFactor is also returned.
        self.scheduler = scheduler
        # The status of the egress proxy IP pool. Valid values:
        # 
        # - **Provisioning**: The pool is being created.
        # 
        # - **Available**: The pool is available.
        # 
        # - **Configuring**: The pool is being reconfigured.
        self.status = status
        # The list of tags.
        self.tags = tags
        # The list of zone and vSwitch mappings for the egress proxy IP pool, including the IP addresses in each zone.
        self.zone_mappings = zone_mappings

    def validate(self):
        if self.tags:
            for v1 in self.tags:
                 if v1:
                    v1.validate()
        if self.zone_mappings:
            for v1 in self.zone_mappings:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.address_type is not None:
            result['AddressType'] = self.address_type

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.description is not None:
            result['Description'] = self.description

        if self.egress_proxy_gateway_id is not None:
            result['EgressProxyGatewayId'] = self.egress_proxy_gateway_id

        if self.egress_proxy_ip_pool_id is not None:
            result['EgressProxyIpPoolId'] = self.egress_proxy_ip_pool_id

        if self.egress_proxy_ip_pool_name is not None:
            result['EgressProxyIpPoolName'] = self.egress_proxy_ip_pool_name

        if self.hash_factor is not None:
            result['HashFactor'] = self.hash_factor

        if self.hash_header_name is not None:
            result['HashHeaderName'] = self.hash_header_name

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.scheduler is not None:
            result['Scheduler'] = self.scheduler

        if self.status is not None:
            result['Status'] = self.status

        result['Tags'] = []
        if self.tags is not None:
            for k1 in self.tags:
                result['Tags'].append(k1.to_map() if k1 else None)

        result['ZoneMappings'] = []
        if self.zone_mappings is not None:
            for k1 in self.zone_mappings:
                result['ZoneMappings'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AddressType') is not None:
            self.address_type = m.get('AddressType')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('EgressProxyGatewayId') is not None:
            self.egress_proxy_gateway_id = m.get('EgressProxyGatewayId')

        if m.get('EgressProxyIpPoolId') is not None:
            self.egress_proxy_ip_pool_id = m.get('EgressProxyIpPoolId')

        if m.get('EgressProxyIpPoolName') is not None:
            self.egress_proxy_ip_pool_name = m.get('EgressProxyIpPoolName')

        if m.get('HashFactor') is not None:
            self.hash_factor = m.get('HashFactor')

        if m.get('HashHeaderName') is not None:
            self.hash_header_name = m.get('HashHeaderName')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Scheduler') is not None:
            self.scheduler = m.get('Scheduler')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        self.tags = []
        if m.get('Tags') is not None:
            for k1 in m.get('Tags'):
                temp_model = main_models.GetEgressProxyIpPoolAttributeResponseBodyTags()
                self.tags.append(temp_model.from_map(k1))

        self.zone_mappings = []
        if m.get('ZoneMappings') is not None:
            for k1 in m.get('ZoneMappings'):
                temp_model = main_models.GetEgressProxyIpPoolAttributeResponseBodyZoneMappings()
                self.zone_mappings.append(temp_model.from_map(k1))

        return self

class GetEgressProxyIpPoolAttributeResponseBodyZoneMappings(DaraModel):
    def __init__(
        self,
        ip_addresses: List[main_models.GetEgressProxyIpPoolAttributeResponseBodyZoneMappingsIpAddresses] = None,
        v_switch_id: str = None,
        zone_id: str = None,
    ):
        # The list of IP addresses in the zone.
        self.ip_addresses = ip_addresses
        # The ID of the vSwitch that corresponds to the zone. Private IPv4 addresses are allocated from the CIDR block of this vSwitch.
        self.v_switch_id = v_switch_id
        # The zone ID. You can call the DescribeZones operation to query information about zones in a region.
        self.zone_id = zone_id

    def validate(self):
        if self.ip_addresses:
            for v1 in self.ip_addresses:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['IpAddresses'] = []
        if self.ip_addresses is not None:
            for k1 in self.ip_addresses:
                result['IpAddresses'].append(k1.to_map() if k1 else None)

        if self.v_switch_id is not None:
            result['VSwitchId'] = self.v_switch_id

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.ip_addresses = []
        if m.get('IpAddresses') is not None:
            for k1 in m.get('IpAddresses'):
                temp_model = main_models.GetEgressProxyIpPoolAttributeResponseBodyZoneMappingsIpAddresses()
                self.ip_addresses.append(temp_model.from_map(k1))

        if m.get('VSwitchId') is not None:
            self.v_switch_id = m.get('VSwitchId')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

class GetEgressProxyIpPoolAttributeResponseBodyZoneMappingsIpAddresses(DaraModel):
    def __init__(
        self,
        eip_allocation_id: str = None,
        private_ipv_4address: str = None,
        public_ipv_4address: str = None,
    ):
        # The ID of the elastic IP address (EIP) instance. This parameter is returned when the AddressType parameter is set to Internet.
        self.eip_allocation_id = eip_allocation_id
        # The private IPv4 address. When the AddressType parameter is set to Intranet, this is a private IPv4 address within the vSwitch CIDR block.
        self.private_ipv_4address = private_ipv_4address
        # The public IPv4 address. When the AddressType parameter is set to Internet, this is the public IPv4 address that corresponds to the elastic IP address (EIP).
        self.public_ipv_4address = public_ipv_4address

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.eip_allocation_id is not None:
            result['EipAllocationId'] = self.eip_allocation_id

        if self.private_ipv_4address is not None:
            result['PrivateIpv4Address'] = self.private_ipv_4address

        if self.public_ipv_4address is not None:
            result['PublicIpv4Address'] = self.public_ipv_4address

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EipAllocationId') is not None:
            self.eip_allocation_id = m.get('EipAllocationId')

        if m.get('PrivateIpv4Address') is not None:
            self.private_ipv_4address = m.get('PrivateIpv4Address')

        if m.get('PublicIpv4Address') is not None:
            self.public_ipv_4address = m.get('PublicIpv4Address')

        return self

class GetEgressProxyIpPoolAttributeResponseBodyTags(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The tag key. The key can be up to 128 characters in length, cannot start with `aliyun` or `acs:`, and cannot contain `http://` or `https://`.
        self.key = key
        # The tag value. The value can be up to 256 characters in length and cannot contain `http://` or `https://`.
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

