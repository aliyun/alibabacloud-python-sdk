# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_epg20260715 import models as main_models
from darabonba.model import DaraModel

class CreateEgressProxyIpPoolRequest(DaraModel):
    def __init__(
        self,
        address_type: str = None,
        client_token: str = None,
        description: str = None,
        dry_run: bool = None,
        egress_proxy_gateway_id: str = None,
        egress_proxy_ip_pool_name: str = None,
        hash_factor: str = None,
        hash_header_name: str = None,
        scheduler: str = None,
        tag: List[main_models.CreateEgressProxyIpPoolRequestTag] = None,
        zone_mappings: List[main_models.CreateEgressProxyIpPoolRequestZoneMappings] = None,
    ):
        # The address type of the egress proxy IP pool. The address type cannot be modified after creation. Valid values:
        # 
        # - **Intranet**: private network address. Only private network IPv4 addresses (PrivateIpv4Address) in a vSwitch are supported.
        # 
        # - **Internet**: public IP address. Only elastic IP addresses (EipAllocationId) are supported.
        # 
        # This parameter is required.
        self.address_type = address_type
        # The client token that is used to ensure the idempotence of the request.
        # 
        # You can use the client to generate the value, but you must ensure that it is unique among different requests. The ClientToken parameter supports only ASCII characters.
        # 
        # > Note If you do not specify this parameter, the system automatically uses the RequestId of the API request as the ClientToken. The RequestId of each API request is different.
        self.client_token = client_token
        # The description of the egress proxy address pool. The description must be 2 to 256 characters in length and can contain Chinese characters, letters, digits, commas (,), periods (.), semicolons (;), forward slashes (/), at signs (@), underscores (_), and hyphens (-).
        self.description = description
        # Specifies whether to perform only a dry run on the request. Valid values:
        # 
        # - **true**: performs a dry run and does not create the egress proxy IP pool. The system checks whether the required parameters are specified, the request format is valid, and the service limits are met. If the request fails the dry run, an error message is returned. If the request passes the dry run, the DryRunOperation error code is returned.
        # 
        # - **false** (default): performs a dry run and sends the request. If the request passes the dry run, an HTTP 2xx status code is returned and the operation is performed.
        self.dry_run = dry_run
        # The ID of the egress proxy gateway to which the egress proxy IP pool belongs.
        # 
        # This parameter is required.
        self.egress_proxy_gateway_id = egress_proxy_gateway_id
        # The name of the egress proxy address pool. The name must be 2 to 128 characters in length. It must start with a letter or a Chinese character and can contain digits, periods (.), underscores (_), and hyphens (-).
        # 
        # This parameter is required.
        self.egress_proxy_ip_pool_name = egress_proxy_ip_pool_name
        # The hash factor used for consistent hash scheduling. This parameter is required when the Scheduler parameter is set to ConsistentHash. Valid values:
        # 
        # - **SourceIP**: source IP address.
        # 
        # - **FiveTuple**: 5-tuple.
        # 
        # - **HttpHeader**: HTTP request header. If this value is used, you must also specify the corresponding HTTP request header name.
        self.hash_factor = hash_factor
        # The name of the custom hash request header. This parameter is required when the HashFactor parameter is set to HttpHeader. The name must be 1 to 128 characters in length.
        self.hash_header_name = hash_header_name
        # The scheduling algorithm for egress IP addresses, which specifies how an egress IP address is selected from the IP pool. Valid values:
        # 
        # - **Random** (default): random scheduling.
        # 
        # - **ConsistentHash**: consistent hashing. If this value is used, you must specify the HashFactor parameter.
        self.scheduler = scheduler
        # The list of tags.
        self.tag = tag
        # The mappings between zones and vSwitches, which are used to specify the zones, vSwitches, and IP addresses for the deployment of the egress proxy IP pool.
        # 
        # This parameter is required.
        self.zone_mappings = zone_mappings

    def validate(self):
        if self.tag:
            for v1 in self.tag:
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

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.description is not None:
            result['Description'] = self.description

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.egress_proxy_gateway_id is not None:
            result['EgressProxyGatewayId'] = self.egress_proxy_gateway_id

        if self.egress_proxy_ip_pool_name is not None:
            result['EgressProxyIpPoolName'] = self.egress_proxy_ip_pool_name

        if self.hash_factor is not None:
            result['HashFactor'] = self.hash_factor

        if self.hash_header_name is not None:
            result['HashHeaderName'] = self.hash_header_name

        if self.scheduler is not None:
            result['Scheduler'] = self.scheduler

        result['Tag'] = []
        if self.tag is not None:
            for k1 in self.tag:
                result['Tag'].append(k1.to_map() if k1 else None)

        result['ZoneMappings'] = []
        if self.zone_mappings is not None:
            for k1 in self.zone_mappings:
                result['ZoneMappings'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AddressType') is not None:
            self.address_type = m.get('AddressType')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('EgressProxyGatewayId') is not None:
            self.egress_proxy_gateway_id = m.get('EgressProxyGatewayId')

        if m.get('EgressProxyIpPoolName') is not None:
            self.egress_proxy_ip_pool_name = m.get('EgressProxyIpPoolName')

        if m.get('HashFactor') is not None:
            self.hash_factor = m.get('HashFactor')

        if m.get('HashHeaderName') is not None:
            self.hash_header_name = m.get('HashHeaderName')

        if m.get('Scheduler') is not None:
            self.scheduler = m.get('Scheduler')

        self.tag = []
        if m.get('Tag') is not None:
            for k1 in m.get('Tag'):
                temp_model = main_models.CreateEgressProxyIpPoolRequestTag()
                self.tag.append(temp_model.from_map(k1))

        self.zone_mappings = []
        if m.get('ZoneMappings') is not None:
            for k1 in m.get('ZoneMappings'):
                temp_model = main_models.CreateEgressProxyIpPoolRequestZoneMappings()
                self.zone_mappings.append(temp_model.from_map(k1))

        return self

class CreateEgressProxyIpPoolRequestZoneMappings(DaraModel):
    def __init__(
        self,
        ip_addresses: List[main_models.CreateEgressProxyIpPoolRequestZoneMappingsIpAddresses] = None,
        ip_count: int = None,
        v_switch_id: str = None,
        zone_id: str = None,
    ):
        # The list of IP addresses. You can specify up to 100 IP addresses for each zone.
        # 
        # - If the AddressType parameter is set to Internet (public IP address), specify EipAllocationId.
        # 
        # - If the AddressType parameter is set to Intranet (private network address), specify PrivateIpv4Address.
        self.ip_addresses = ip_addresses
        # The number of private IPv4 addresses to be automatically allocated. This parameter takes effect only when the AddressType parameter is set to Intranet. The system automatically allocates the specified number of private IPv4 addresses in the vSwitch corresponding to the zone.
        # 
        # > Note If you specify both PrivateIpv4Address in IpAddresses and IpCount, the number of specified PrivateIpv4Address values cannot exceed the value of IpCount.
        self.ip_count = ip_count
        # The ID of the vSwitch corresponding to the zone. Private IPv4 addresses are allocated from the CIDR block of the vSwitch.
        # 
        # This parameter is required.
        self.v_switch_id = v_switch_id
        # The zone ID. You can call the DescribeZones operation to query the zone information corresponding to the zone ID.
        # 
        # This parameter is required.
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

        if self.ip_count is not None:
            result['IpCount'] = self.ip_count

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
                temp_model = main_models.CreateEgressProxyIpPoolRequestZoneMappingsIpAddresses()
                self.ip_addresses.append(temp_model.from_map(k1))

        if m.get('IpCount') is not None:
            self.ip_count = m.get('IpCount')

        if m.get('VSwitchId') is not None:
            self.v_switch_id = m.get('VSwitchId')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

class CreateEgressProxyIpPoolRequestZoneMappingsIpAddresses(DaraModel):
    def __init__(
        self,
        eip_allocation_id: str = None,
        private_ipv_4address: str = None,
    ):
        # The ID of the elastic IP address (EIP) instance. Specify this parameter only when the AddressType parameter is set to Internet.
        self.eip_allocation_id = eip_allocation_id
        # The private network IPv4 address. The address must be an active address in the vSwitch CIDR block. Specify this parameter only when the AddressType parameter is set to Intranet.
        self.private_ipv_4address = private_ipv_4address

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

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EipAllocationId') is not None:
            self.eip_allocation_id = m.get('EipAllocationId')

        if m.get('PrivateIpv4Address') is not None:
            self.private_ipv_4address = m.get('PrivateIpv4Address')

        return self

class CreateEgressProxyIpPoolRequestTag(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The tag key. The key can be up to 128 characters in length. It cannot start with `aliyun` or `acs:`, and cannot contain `http://` or `https://`.
        self.key = key
        # The tag value. The value can be up to 256 characters in length, and cannot contain `http://` or `https://`.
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

