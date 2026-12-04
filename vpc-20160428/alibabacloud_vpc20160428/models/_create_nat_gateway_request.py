# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_vpc20160428 import models as main_models
from darabonba.model import DaraModel

class CreateNatGatewayRequest(DaraModel):
    def __init__(
        self,
        access_mode: main_models.CreateNatGatewayRequestAccessMode = None,
        auto_pay: bool = None,
        availability_mode: str = None,
        client_token: str = None,
        description: str = None,
        duration: str = None,
        eip_bind_mode: str = None,
        icmp_reply_enabled: bool = None,
        instance_charge_type: str = None,
        internet_charge_type: str = None,
        ipv_4prefix: str = None,
        ipv_6config: main_models.CreateNatGatewayRequestIpv6Config = None,
        name: str = None,
        nat_ip: str = None,
        nat_type: str = None,
        network_type: str = None,
        owner_account: str = None,
        owner_id: int = None,
        pricing_cycle: str = None,
        private_link_enabled: bool = None,
        region_id: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        security_protection_enabled: bool = None,
        spec: str = None,
        tag: List[main_models.CreateNatGatewayRequestTag] = None,
        v_switch_id: str = None,
        vpc_id: str = None,
    ):
        # The access mode for reverse access to the VPC NAT gateway.
        self.access_mode = access_mode
        # Subscription Internet NAT gateways are no longer available for purchase. This parameter is no longer used.
        # 
        # >Notice:  This parameter is deprecated.
        self.auto_pay = auto_pay
        # The disaster recovery type of the NAT gateway. Valid values:
        # 
        # - **CrossAZ**: cross-zone disaster recovery.
        # - **SingleAZ**: single-zone disaster recovery.
        self.availability_mode = availability_mode
        # The client token that is used to ensure the idempotence of the request.
        # 
        # You can use the client to generate the value, and you must ensure that the value is unique among different requests.
        # 
        # > If you do not specify this parameter, the system automatically uses the **RequestId** of the API request as the **ClientToken**. The **RequestId** of each API request may be different.
        self.client_token = client_token
        # The description of the NAT gateway.
        # 
        # The description can be left empty or be 2 to 256 characters in length. It cannot start with `http://` or `https://`.
        self.description = description
        # Subscription Internet NAT gateways are no longer available for purchase. This parameter is no longer used.
        self.duration = duration
        # The EIP attach pattern of the NAT gateway. Valid values:
        # - **MULTI_BINDED** (default): multi-EIP to network interface controller (NIC) pattern.
        # - **NAT**: standard EIP pattern, which is compatible with IPv4 gateways.
        #   > When the EIP attach pattern of the NAT gateway is set to the standard EIP pattern, the EIP occupies a private IP address of the vSwitch to which the NAT gateway belongs. Make sure that the vSwitch has sufficient private IP addresses. If the vSwitch does not have available idle private IP addresses, you cannot attach new EIPs. When the EIP attach pattern of the NAT gateway is set to the standard EIP pattern, the NAT gateway supports a maximum of 50 EIPs to be attached.
        self.eip_bind_mode = eip_bind_mode
        # Specifies whether to enable ICMP echo reply. Valid values:
        # 
        # - **true** (default): enables ICMP echo reply.
        # - **false**: disables ICMP echo reply.
        self.icmp_reply_enabled = icmp_reply_enabled
        # The billing method of the NAT gateway. Valid values:
        # 
        # **PostPaid** (default): pay-as-you-go.
        #           
        # For more information, see [Billing of Internet NAT gateways](https://help.aliyun.com/document_detail/48126.html) and [Billing of VPC NAT gateways](https://help.aliyun.com/document_detail/270913.html).
        self.instance_charge_type = instance_charge_type
        # The metering method of the NAT gateway. Valid values: **PayByLcu**: pay-by-LCU.
        self.internet_charge_type = internet_charge_type
        # The IP prefix CIDR block that is used to create NAT IP addresses in batches. Use an unassigned reserved CIDR block in the vSwitch to which the NAT gateway belongs.
        # > This parameter takes effect only for VPC NAT gateways.
        self.ipv_4prefix = ipv_4prefix
        # The IPv6 configuration information.
        self.ipv_6config = ipv_6config
        # The name of the NAT gateway.
        # 
        # The name must be 2 to 128 characters in length, and must start with a letter or Chinese character. It can contain digits, underscores (_), and hyphens (-).
        # 
        # If you do not specify this parameter, the system creates a default name for the NAT gateway.
        self.name = name
        # The private IP address that is allocated to the NAT gateway. Use an unallocated IP address in the vSwitch CIDR block to which the NAT gateway belongs. If this parameter is left empty, an IP address is randomly allocated.
        # > This parameter takes effect only for VPC NAT gateways.
        self.nat_ip = nat_ip
        # The type of the NAT gateway. Valid values: **Enhanced**: enhanced NAT gateway.
        self.nat_type = nat_type
        # The type of the NAT gateway that you want to create. Valid values:
        # 
        # - **internet**: Internet NAT gateway.
        # 
        # - **intranet**: VPC NAT gateway.
        self.network_type = network_type
        self.owner_account = owner_account
        self.owner_id = owner_id
        # Subscription Internet NAT gateways are no longer available for purchase. This parameter is no longer used.
        self.pricing_cycle = pricing_cycle
        # Specifies whether to enable PrivateLink. Valid values:
        # 
        # - true: enables PrivateLink.
        # 
        # - false (default): disables PrivateLink.
        self.private_link_enabled = private_link_enabled
        # The region ID of the NAT gateway.
        # 
        # You can call the [DescribeRegions](https://help.aliyun.com/document_detail/36063.html) operation to query the region ID.
        # 
        # This parameter is required.
        self.region_id = region_id
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # Specifies whether to enable the firewall feature. Valid values:
        # 
        # - **false** (default): disables the firewall feature.
        # >Notice:  This parameter is deprecated.
        self.security_protection_enabled = security_protection_enabled
        # Subscription Internet NAT gateways are no longer available for purchase. This parameter is no longer used.
        self.spec = spec
        # The list of tags.
        self.tag = tag
        # The ID of the vSwitch to which the NAT gateway belongs.
        # 
        # When you create a NAT gateway, you must specify the vSwitch to which the NAT gateway belongs. The system allocates an idle private IP address from the vSwitch to the NAT gateway.
        # 
        # - If you want to create a NAT gateway in an existing vSwitch, make sure that the zone to which the vSwitch belongs supports NAT gateways and the vSwitch has available IP addresses.
        # 
        # - If you have not created a vSwitch, create a vSwitch in a zone that supports NAT gateways, and then specify the vSwitch to which the NAT gateway belongs.
        # 
        # > You can call the [ListEnhanhcedNatGatewayAvailableZones](https://api.aliyun.com/document/Vpc/2016-04-28/ListEnhanhcedNatGatewayAvailableZones) operation to query the zones that support NAT gateways, and call the [DescribeVSwitches](https://help.aliyun.com/document_detail/35748.html) operation to query the available IP address count in a vSwitch.
        self.v_switch_id = v_switch_id
        # The ID of the VPC where you want to create the NAT gateway.
        # 
        # This parameter is required.
        self.vpc_id = vpc_id

    def validate(self):
        if self.access_mode:
            self.access_mode.validate()
        if self.ipv_6config:
            self.ipv_6config.validate()
        if self.tag:
            for v1 in self.tag:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_mode is not None:
            result['AccessMode'] = self.access_mode.to_map()

        if self.auto_pay is not None:
            result['AutoPay'] = self.auto_pay

        if self.availability_mode is not None:
            result['AvailabilityMode'] = self.availability_mode

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.description is not None:
            result['Description'] = self.description

        if self.duration is not None:
            result['Duration'] = self.duration

        if self.eip_bind_mode is not None:
            result['EipBindMode'] = self.eip_bind_mode

        if self.icmp_reply_enabled is not None:
            result['IcmpReplyEnabled'] = self.icmp_reply_enabled

        if self.instance_charge_type is not None:
            result['InstanceChargeType'] = self.instance_charge_type

        if self.internet_charge_type is not None:
            result['InternetChargeType'] = self.internet_charge_type

        if self.ipv_4prefix is not None:
            result['Ipv4Prefix'] = self.ipv_4prefix

        if self.ipv_6config is not None:
            result['Ipv6Config'] = self.ipv_6config.to_map()

        if self.name is not None:
            result['Name'] = self.name

        if self.nat_ip is not None:
            result['NatIp'] = self.nat_ip

        if self.nat_type is not None:
            result['NatType'] = self.nat_type

        if self.network_type is not None:
            result['NetworkType'] = self.network_type

        if self.owner_account is not None:
            result['OwnerAccount'] = self.owner_account

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.pricing_cycle is not None:
            result['PricingCycle'] = self.pricing_cycle

        if self.private_link_enabled is not None:
            result['PrivateLinkEnabled'] = self.private_link_enabled

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.security_protection_enabled is not None:
            result['SecurityProtectionEnabled'] = self.security_protection_enabled

        if self.spec is not None:
            result['Spec'] = self.spec

        result['Tag'] = []
        if self.tag is not None:
            for k1 in self.tag:
                result['Tag'].append(k1.to_map() if k1 else None)

        if self.v_switch_id is not None:
            result['VSwitchId'] = self.v_switch_id

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessMode') is not None:
            temp_model = main_models.CreateNatGatewayRequestAccessMode()
            self.access_mode = temp_model.from_map(m.get('AccessMode'))

        if m.get('AutoPay') is not None:
            self.auto_pay = m.get('AutoPay')

        if m.get('AvailabilityMode') is not None:
            self.availability_mode = m.get('AvailabilityMode')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Duration') is not None:
            self.duration = m.get('Duration')

        if m.get('EipBindMode') is not None:
            self.eip_bind_mode = m.get('EipBindMode')

        if m.get('IcmpReplyEnabled') is not None:
            self.icmp_reply_enabled = m.get('IcmpReplyEnabled')

        if m.get('InstanceChargeType') is not None:
            self.instance_charge_type = m.get('InstanceChargeType')

        if m.get('InternetChargeType') is not None:
            self.internet_charge_type = m.get('InternetChargeType')

        if m.get('Ipv4Prefix') is not None:
            self.ipv_4prefix = m.get('Ipv4Prefix')

        if m.get('Ipv6Config') is not None:
            temp_model = main_models.CreateNatGatewayRequestIpv6Config()
            self.ipv_6config = temp_model.from_map(m.get('Ipv6Config'))

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('NatIp') is not None:
            self.nat_ip = m.get('NatIp')

        if m.get('NatType') is not None:
            self.nat_type = m.get('NatType')

        if m.get('NetworkType') is not None:
            self.network_type = m.get('NetworkType')

        if m.get('OwnerAccount') is not None:
            self.owner_account = m.get('OwnerAccount')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('PricingCycle') is not None:
            self.pricing_cycle = m.get('PricingCycle')

        if m.get('PrivateLinkEnabled') is not None:
            self.private_link_enabled = m.get('PrivateLinkEnabled')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('SecurityProtectionEnabled') is not None:
            self.security_protection_enabled = m.get('SecurityProtectionEnabled')

        if m.get('Spec') is not None:
            self.spec = m.get('Spec')

        self.tag = []
        if m.get('Tag') is not None:
            for k1 in m.get('Tag'):
                temp_model = main_models.CreateNatGatewayRequestTag()
                self.tag.append(temp_model.from_map(k1))

        if m.get('VSwitchId') is not None:
            self.v_switch_id = m.get('VSwitchId')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        return self

class CreateNatGatewayRequestTag(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The tag key. When you call the API operation, use the Tag.N.Key format. Valid values of N: 1 to 20. The tag key cannot be an empty string. The tag key can be up to 128 characters in length, and cannot start with aliyun or acs:. It cannot contain http:// or https://.
        self.key = key
        # The tag value. When you call the API operation, use the Tag.N.Value format. Valid values of N: 1 to 20. The tag value cannot be an empty string. The tag value can be up to 128 characters in length, and cannot start with aliyun or acs:. It cannot contain http:// or https://.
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

class CreateNatGatewayRequestIpv6Config(DaraModel):
    def __init__(
        self,
        ipv_6enabled: bool = None,
    ):
        # Specifies whether to enable IPv6. Valid values:
        # 
        # - **true**: enables IPv6.
        # 
        # - **false** (default): disables IPv6.
        self.ipv_6enabled = ipv_6enabled

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ipv_6enabled is not None:
            result['Ipv6Enabled'] = self.ipv_6enabled

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Ipv6Enabled') is not None:
            self.ipv_6enabled = m.get('Ipv6Enabled')

        return self

class CreateNatGatewayRequestAccessMode(DaraModel):
    def __init__(
        self,
        mode_value: str = None,
        tunnel_type: str = None,
    ):
        # The access mode. Valid values:
        # 
        # - **route**: route mode.
        # 
        # - **tunnel**: tunnel mode.
        # 
        # > When this field is specified, the **PrivateLinkEnabled** field must be set to **true**.
        self.mode_value = mode_value
        # The tunnel mode type. Valid values:
        # 
        # - **geneve**: Geneve.
        # 
        # > This value is valid only when the access mode is set to tunnel mode.
        self.tunnel_type = tunnel_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.mode_value is not None:
            result['ModeValue'] = self.mode_value

        if self.tunnel_type is not None:
            result['TunnelType'] = self.tunnel_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ModeValue') is not None:
            self.mode_value = m.get('ModeValue')

        if m.get('TunnelType') is not None:
            self.tunnel_type = m.get('TunnelType')

        return self

