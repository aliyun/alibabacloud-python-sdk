# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_vpc20160428 import models as main_models
from darabonba.model import DaraModel

class ModifyVpnAttachmentAttributeResponseBody(DaraModel):
    def __init__(
        self,
        attach_instance_id: str = None,
        attach_type: str = None,
        create_time: int = None,
        customer_gateway_id: str = None,
        description: str = None,
        effect_immediately: bool = None,
        enable_dpd: bool = None,
        enable_nat_traversal: bool = None,
        enable_tunnels_bgp: bool = None,
        ike_config: main_models.ModifyVpnAttachmentAttributeResponseBodyIkeConfig = None,
        ipsec_config: main_models.ModifyVpnAttachmentAttributeResponseBodyIpsecConfig = None,
        local_ipv_6subnet: str = None,
        local_subnet: str = None,
        name: str = None,
        network_type: str = None,
        remote_ipv_6subnet: str = None,
        remote_subnet: str = None,
        request_id: str = None,
        resource_group_id: str = None,
        spec: str = None,
        status: str = None,
        tunnel_inside_ip_version: str = None,
        tunnel_options_specification: List[main_models.ModifyVpnAttachmentAttributeResponseBodyTunnelOptionsSpecification] = None,
        vco_health_check: main_models.ModifyVpnAttachmentAttributeResponseBodyVcoHealthCheck = None,
        vpn_bgp_config: main_models.ModifyVpnAttachmentAttributeResponseBodyVpnBgpConfig = None,
        vpn_connection_id: str = None,
        vpn_gateway_id: str = None,
    ):
        # The instance ID of the Cloud Enterprise Network (CEN) to which the forward routing vRouter instance attached to the IPsec-VPN connection belongs.
        self.attach_instance_id = attach_instance_id
        # The type of the resource associated with the IPsec-VPN connection. Valid values:
        # - **CEN**: The IPsec-VPN connection is associated with a transit router instance.
        # - **VPNGW**: The IPsec-VPN connection is associated with a VPN gateway instance.
        # - **NO_ASSOCIATED**: The IPsec-VPN connection is not associated with any resource.
        self.attach_type = attach_type
        # The timestamp when the IPsec-VPN connection was created. Unit: milliseconds.
        # The timestamp follows the UNIX timestamp format, which specifies the number of milliseconds that have elapsed since January 1, 1970, 00:00:00 UTC.
        self.create_time = create_time
        # The ID of the customer gateway associated with the IPsec-VPN connection.
        # This parameter is returned only for IPsec-VPN connections in single-tunnel mode.
        self.customer_gateway_id = customer_gateway_id
        # The description of the IPsec-VPN connection.
        self.description = description
        # Specifies whether the configuration of the IPsec-VPN connection takes effect immediately. Valid values:
        # - **true**: Yes.
        # - **false**: No.
        self.effect_immediately = effect_immediately
        # Specifies whether dead peer detection (DPD) is enabled for the IPsec-VPN connection. Valid values:
        # - **true**: Enabled.
        # - **false**: Disabled.
        # This parameter is returned only for IPsec-VPN connections in single-tunnel mode.
        self.enable_dpd = enable_dpd
        # Specifies whether NAT traversal is enabled for the IPsec-VPN connection. Valid values:
        # - **true**: Enabled.
        # - **false**: Disabled.
        # This parameter is returned only for IPsec-VPN connections in single-tunnel mode.
        self.enable_nat_traversal = enable_nat_traversal
        # The enabling status of BGP for the tunnel. Valid values:
        # - **true**: Enabled.
        # - **false**: Disabled.
        # This parameter is returned only for IPsec-VPN connections in dual-tunnel mode.
        self.enable_tunnels_bgp = enable_tunnels_bgp
        # The configuration of Phase 1 negotiations.
        # The parameters in the **IkeConfig** array are returned only for IPsec-VPN connections in single-tunnel mode.
        self.ike_config = ike_config
        # The configuration of Phase 2 negotiations.
        # The parameters in the **IpsecConfig** array are returned only for IPsec-VPN connections in single-tunnel mode.
        self.ipsec_config = ipsec_config
        # The IPv6 CIDR block on the local VPC side that needs to communicate with the peer in inner IPv6 scenarios. Separate multiple CIDR blocks with commas (,). This parameter is mutually exclusive with LocalSubnet.
        self.local_ipv_6subnet = local_ipv_6subnet
        # The CIDR block on the Alibaba Cloud side, such as the CIDR block of a VPC, that needs to communicate with the data center.
        self.local_subnet = local_subnet
        # The name of the IPsec-VPN connection.
        self.name = name
        # The network type of the IPsec-VPN connection. Valid values:
        # - **public**: Internet.
        # - **private**: Private network.
        self.network_type = network_type
        # The IPv6 CIDR block on the peer IDC side that needs to communicate with the local end in inner IPv6 scenarios. Separate multiple CIDR blocks with commas (,). This parameter is mutually exclusive with RemoteSubnet.
        self.remote_ipv_6subnet = remote_ipv_6subnet
        # The CIDR block on the data center side that needs to communicate with Alibaba Cloud.
        self.remote_subnet = remote_subnet
        # The request ID.
        self.request_id = request_id
        # The ID of the resource group to which the IPsec-VPN connection belongs.
        # You can call the [ListResourceGroups](https://help.aliyun.com/document_detail/158855.html) operation to query resource group information.
        self.resource_group_id = resource_group_id
        # The bandwidth specification of the IPsec-VPN connection.
        # In the return value, **M** indicates the unit **Mbps**.
        self.spec = spec
        # The status of the IPsec-VPN connection. Valid values:
        # - **ike_sa_not_established**: Phase 1 negotiations failed.
        # - **ike_sa_established**: Phase 1 negotiations succeeded.
        # - **ipsec_sa_not_established**: Phase 2 negotiations failed.
        # - **ipsec_sa_established**: Phase 2 negotiations succeeded.
        self.status = status
        # The inner IP protocol stack version of the tunnel. Valid values: ipv4 (default) and ipv6. This parameter cannot be modified after the connection is created.
        self.tunnel_inside_ip_version = tunnel_inside_ip_version
        # The tunnel configuration of the IPsec-VPN connection.
        # The parameters in the **TunnelOptionsSpecification** array are returned only for IPsec-VPN connections in dual-tunnel mode.
        self.tunnel_options_specification = tunnel_options_specification
        # The health check configuration of the IPsec-VPN connection.
        # The parameters in the **VcoHealthCheck** array are returned only for IPsec-VPN connections in single-tunnel mode.
        self.vco_health_check = vco_health_check
        # The BGP configuration of the IPsec-VPN connection.
        # 
        # Parameters in the **VpnBgpConfig** array are returned only for IPsec-VPN connections in single-tunnel mode.
        self.vpn_bgp_config = vpn_bgp_config
        # The ID of the IPsec-VPN connection.
        self.vpn_connection_id = vpn_connection_id
        # The ID of the VPN gateway instance associated with the IPsec-VPN connection.
        # 
        # **vpn-not-exist**: The IPsec-VPN connection is not associated with a VPN gateway instance.
        self.vpn_gateway_id = vpn_gateway_id

    def validate(self):
        if self.ike_config:
            self.ike_config.validate()
        if self.ipsec_config:
            self.ipsec_config.validate()
        if self.tunnel_options_specification:
            for v1 in self.tunnel_options_specification:
                 if v1:
                    v1.validate()
        if self.vco_health_check:
            self.vco_health_check.validate()
        if self.vpn_bgp_config:
            self.vpn_bgp_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attach_instance_id is not None:
            result['AttachInstanceId'] = self.attach_instance_id

        if self.attach_type is not None:
            result['AttachType'] = self.attach_type

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.customer_gateway_id is not None:
            result['CustomerGatewayId'] = self.customer_gateway_id

        if self.description is not None:
            result['Description'] = self.description

        if self.effect_immediately is not None:
            result['EffectImmediately'] = self.effect_immediately

        if self.enable_dpd is not None:
            result['EnableDpd'] = self.enable_dpd

        if self.enable_nat_traversal is not None:
            result['EnableNatTraversal'] = self.enable_nat_traversal

        if self.enable_tunnels_bgp is not None:
            result['EnableTunnelsBgp'] = self.enable_tunnels_bgp

        if self.ike_config is not None:
            result['IkeConfig'] = self.ike_config.to_map()

        if self.ipsec_config is not None:
            result['IpsecConfig'] = self.ipsec_config.to_map()

        if self.local_ipv_6subnet is not None:
            result['LocalIpv6Subnet'] = self.local_ipv_6subnet

        if self.local_subnet is not None:
            result['LocalSubnet'] = self.local_subnet

        if self.name is not None:
            result['Name'] = self.name

        if self.network_type is not None:
            result['NetworkType'] = self.network_type

        if self.remote_ipv_6subnet is not None:
            result['RemoteIpv6Subnet'] = self.remote_ipv_6subnet

        if self.remote_subnet is not None:
            result['RemoteSubnet'] = self.remote_subnet

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.spec is not None:
            result['Spec'] = self.spec

        if self.status is not None:
            result['Status'] = self.status

        if self.tunnel_inside_ip_version is not None:
            result['TunnelInsideIpVersion'] = self.tunnel_inside_ip_version

        result['TunnelOptionsSpecification'] = []
        if self.tunnel_options_specification is not None:
            for k1 in self.tunnel_options_specification:
                result['TunnelOptionsSpecification'].append(k1.to_map() if k1 else None)

        if self.vco_health_check is not None:
            result['VcoHealthCheck'] = self.vco_health_check.to_map()

        if self.vpn_bgp_config is not None:
            result['VpnBgpConfig'] = self.vpn_bgp_config.to_map()

        if self.vpn_connection_id is not None:
            result['VpnConnectionId'] = self.vpn_connection_id

        if self.vpn_gateway_id is not None:
            result['VpnGatewayId'] = self.vpn_gateway_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AttachInstanceId') is not None:
            self.attach_instance_id = m.get('AttachInstanceId')

        if m.get('AttachType') is not None:
            self.attach_type = m.get('AttachType')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('CustomerGatewayId') is not None:
            self.customer_gateway_id = m.get('CustomerGatewayId')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('EffectImmediately') is not None:
            self.effect_immediately = m.get('EffectImmediately')

        if m.get('EnableDpd') is not None:
            self.enable_dpd = m.get('EnableDpd')

        if m.get('EnableNatTraversal') is not None:
            self.enable_nat_traversal = m.get('EnableNatTraversal')

        if m.get('EnableTunnelsBgp') is not None:
            self.enable_tunnels_bgp = m.get('EnableTunnelsBgp')

        if m.get('IkeConfig') is not None:
            temp_model = main_models.ModifyVpnAttachmentAttributeResponseBodyIkeConfig()
            self.ike_config = temp_model.from_map(m.get('IkeConfig'))

        if m.get('IpsecConfig') is not None:
            temp_model = main_models.ModifyVpnAttachmentAttributeResponseBodyIpsecConfig()
            self.ipsec_config = temp_model.from_map(m.get('IpsecConfig'))

        if m.get('LocalIpv6Subnet') is not None:
            self.local_ipv_6subnet = m.get('LocalIpv6Subnet')

        if m.get('LocalSubnet') is not None:
            self.local_subnet = m.get('LocalSubnet')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('NetworkType') is not None:
            self.network_type = m.get('NetworkType')

        if m.get('RemoteIpv6Subnet') is not None:
            self.remote_ipv_6subnet = m.get('RemoteIpv6Subnet')

        if m.get('RemoteSubnet') is not None:
            self.remote_subnet = m.get('RemoteSubnet')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('Spec') is not None:
            self.spec = m.get('Spec')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TunnelInsideIpVersion') is not None:
            self.tunnel_inside_ip_version = m.get('TunnelInsideIpVersion')

        self.tunnel_options_specification = []
        if m.get('TunnelOptionsSpecification') is not None:
            for k1 in m.get('TunnelOptionsSpecification'):
                temp_model = main_models.ModifyVpnAttachmentAttributeResponseBodyTunnelOptionsSpecification()
                self.tunnel_options_specification.append(temp_model.from_map(k1))

        if m.get('VcoHealthCheck') is not None:
            temp_model = main_models.ModifyVpnAttachmentAttributeResponseBodyVcoHealthCheck()
            self.vco_health_check = temp_model.from_map(m.get('VcoHealthCheck'))

        if m.get('VpnBgpConfig') is not None:
            temp_model = main_models.ModifyVpnAttachmentAttributeResponseBodyVpnBgpConfig()
            self.vpn_bgp_config = temp_model.from_map(m.get('VpnBgpConfig'))

        if m.get('VpnConnectionId') is not None:
            self.vpn_connection_id = m.get('VpnConnectionId')

        if m.get('VpnGatewayId') is not None:
            self.vpn_gateway_id = m.get('VpnGatewayId')

        return self

class ModifyVpnAttachmentAttributeResponseBodyVpnBgpConfig(DaraModel):
    def __init__(
        self,
        enable_bgp: str = None,
        local_asn: int = None,
        local_bgp_ip: str = None,
        peer_asn: int = None,
        peer_bgp_ip: str = None,
        status: str = None,
        tunnel_cidr: str = None,
    ):
        # Specifies whether BGP is enabled for the IPsec-VPN connection.
        # 
        # - **true**: Enabled.
        # - **false**: Disabled.
        self.enable_bgp = enable_bgp
        # The autonomous system number (ASN) on the Alibaba Cloud side.
        self.local_asn = local_asn
        # The BGP IP address on the Alibaba Cloud side.
        self.local_bgp_ip = local_bgp_ip
        # The autonomous system number (ASN) on the data center side.
        self.peer_asn = peer_asn
        # The BGP IP address on the data center side.
        self.peer_bgp_ip = peer_bgp_ip
        # The BGP negotiation status.
        # 
        # - **success**: Normal.
        # - **false**: Abnormal.
        self.status = status
        # The CIDR block of the IPsec tunnel.
        self.tunnel_cidr = tunnel_cidr

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enable_bgp is not None:
            result['EnableBgp'] = self.enable_bgp

        if self.local_asn is not None:
            result['LocalAsn'] = self.local_asn

        if self.local_bgp_ip is not None:
            result['LocalBgpIp'] = self.local_bgp_ip

        if self.peer_asn is not None:
            result['PeerAsn'] = self.peer_asn

        if self.peer_bgp_ip is not None:
            result['PeerBgpIp'] = self.peer_bgp_ip

        if self.status is not None:
            result['Status'] = self.status

        if self.tunnel_cidr is not None:
            result['TunnelCidr'] = self.tunnel_cidr

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EnableBgp') is not None:
            self.enable_bgp = m.get('EnableBgp')

        if m.get('LocalAsn') is not None:
            self.local_asn = m.get('LocalAsn')

        if m.get('LocalBgpIp') is not None:
            self.local_bgp_ip = m.get('LocalBgpIp')

        if m.get('PeerAsn') is not None:
            self.peer_asn = m.get('PeerAsn')

        if m.get('PeerBgpIp') is not None:
            self.peer_bgp_ip = m.get('PeerBgpIp')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TunnelCidr') is not None:
            self.tunnel_cidr = m.get('TunnelCidr')

        return self

class ModifyVpnAttachmentAttributeResponseBodyVcoHealthCheck(DaraModel):
    def __init__(
        self,
        dip: str = None,
        enable: str = None,
        interval: int = None,
        policy: str = None,
        retry: int = None,
        sip: str = None,
    ):
        # The destination IP address for health checks.
        self.dip = dip
        # Specifies whether the health check feature is enabled for the IPsec-VPN connection. Valid values:
        # - **true**: Enabled.
        # - **false**: Disabled.
        self.enable = enable
        # The retry interval for health checks. Unit: seconds.
        self.interval = interval
        # Specifies whether to revoke published routes when a health check fails.
        # 
        # - **revoke_route**: Revokes the published routes.
        # - **reserve_route**: Retains the published routes.
        self.policy = policy
        # The number of health check retries.
        self.retry = retry
        # The source IP address for health checks.
        self.sip = sip

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dip is not None:
            result['Dip'] = self.dip

        if self.enable is not None:
            result['Enable'] = self.enable

        if self.interval is not None:
            result['Interval'] = self.interval

        if self.policy is not None:
            result['Policy'] = self.policy

        if self.retry is not None:
            result['Retry'] = self.retry

        if self.sip is not None:
            result['Sip'] = self.sip

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Dip') is not None:
            self.dip = m.get('Dip')

        if m.get('Enable') is not None:
            self.enable = m.get('Enable')

        if m.get('Interval') is not None:
            self.interval = m.get('Interval')

        if m.get('Policy') is not None:
            self.policy = m.get('Policy')

        if m.get('Retry') is not None:
            self.retry = m.get('Retry')

        if m.get('Sip') is not None:
            self.sip = m.get('Sip')

        return self

class ModifyVpnAttachmentAttributeResponseBodyTunnelOptionsSpecification(DaraModel):
    def __init__(
        self,
        customer_gateway_id: str = None,
        enable_dpd: bool = None,
        enable_nat_traversal: bool = None,
        internet_ip: str = None,
        role: str = None,
        state: str = None,
        tunnel_bgp_config: main_models.ModifyVpnAttachmentAttributeResponseBodyTunnelOptionsSpecificationTunnelBgpConfig = None,
        tunnel_id: str = None,
        tunnel_ike_config: main_models.ModifyVpnAttachmentAttributeResponseBodyTunnelOptionsSpecificationTunnelIkeConfig = None,
        tunnel_index: int = None,
        tunnel_ipsec_config: main_models.ModifyVpnAttachmentAttributeResponseBodyTunnelOptionsSpecificationTunnelIpsecConfig = None,
    ):
        # The ID of the customer gateway associated with the tunnel.
        self.customer_gateway_id = customer_gateway_id
        # Specifies whether DPD is enabled for the tunnel. Valid values:
        # - **true**: Enabled.
        # - **false**: Disabled.
        self.enable_dpd = enable_dpd
        # Specifies whether NAT traversal is enabled for the tunnel. Valid values:
        # - **true**: Enabled.
        # - **false**: Disabled.
        self.enable_nat_traversal = enable_nat_traversal
        # The IP address of the gateway on the Alibaba Cloud side of the tunnel.
        self.internet_ip = internet_ip
        # The role of the tunnel. Valid values:
        # - **master**: The tunnel is the primary tunnel.
        # - **slave**: The tunnel is the secondary tunnel.
        self.role = role
        # The state of the tunnel. Valid values:
        # - **active**: Normal.
        # - **updating**: Updating.
        # - **deleting**: Deleting.
        self.state = state
        # The BGP configuration of the tunnel.
        self.tunnel_bgp_config = tunnel_bgp_config
        # The ID of the tunnel.
        self.tunnel_id = tunnel_id
        # The configuration of Phase 1 negotiations.
        self.tunnel_ike_config = tunnel_ike_config
        # The creation sequence of the tunnel.
        # 
        # - **1**: the first tunnel.
        # - **2**: the second tunnel.
        self.tunnel_index = tunnel_index
        # The configuration of Phase 2 negotiations.
        self.tunnel_ipsec_config = tunnel_ipsec_config

    def validate(self):
        if self.tunnel_bgp_config:
            self.tunnel_bgp_config.validate()
        if self.tunnel_ike_config:
            self.tunnel_ike_config.validate()
        if self.tunnel_ipsec_config:
            self.tunnel_ipsec_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.customer_gateway_id is not None:
            result['CustomerGatewayId'] = self.customer_gateway_id

        if self.enable_dpd is not None:
            result['EnableDpd'] = self.enable_dpd

        if self.enable_nat_traversal is not None:
            result['EnableNatTraversal'] = self.enable_nat_traversal

        if self.internet_ip is not None:
            result['InternetIp'] = self.internet_ip

        if self.role is not None:
            result['Role'] = self.role

        if self.state is not None:
            result['State'] = self.state

        if self.tunnel_bgp_config is not None:
            result['TunnelBgpConfig'] = self.tunnel_bgp_config.to_map()

        if self.tunnel_id is not None:
            result['TunnelId'] = self.tunnel_id

        if self.tunnel_ike_config is not None:
            result['TunnelIkeConfig'] = self.tunnel_ike_config.to_map()

        if self.tunnel_index is not None:
            result['TunnelIndex'] = self.tunnel_index

        if self.tunnel_ipsec_config is not None:
            result['TunnelIpsecConfig'] = self.tunnel_ipsec_config.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CustomerGatewayId') is not None:
            self.customer_gateway_id = m.get('CustomerGatewayId')

        if m.get('EnableDpd') is not None:
            self.enable_dpd = m.get('EnableDpd')

        if m.get('EnableNatTraversal') is not None:
            self.enable_nat_traversal = m.get('EnableNatTraversal')

        if m.get('InternetIp') is not None:
            self.internet_ip = m.get('InternetIp')

        if m.get('Role') is not None:
            self.role = m.get('Role')

        if m.get('State') is not None:
            self.state = m.get('State')

        if m.get('TunnelBgpConfig') is not None:
            temp_model = main_models.ModifyVpnAttachmentAttributeResponseBodyTunnelOptionsSpecificationTunnelBgpConfig()
            self.tunnel_bgp_config = temp_model.from_map(m.get('TunnelBgpConfig'))

        if m.get('TunnelId') is not None:
            self.tunnel_id = m.get('TunnelId')

        if m.get('TunnelIkeConfig') is not None:
            temp_model = main_models.ModifyVpnAttachmentAttributeResponseBodyTunnelOptionsSpecificationTunnelIkeConfig()
            self.tunnel_ike_config = temp_model.from_map(m.get('TunnelIkeConfig'))

        if m.get('TunnelIndex') is not None:
            self.tunnel_index = m.get('TunnelIndex')

        if m.get('TunnelIpsecConfig') is not None:
            temp_model = main_models.ModifyVpnAttachmentAttributeResponseBodyTunnelOptionsSpecificationTunnelIpsecConfig()
            self.tunnel_ipsec_config = temp_model.from_map(m.get('TunnelIpsecConfig'))

        return self

class ModifyVpnAttachmentAttributeResponseBodyTunnelOptionsSpecificationTunnelIpsecConfig(DaraModel):
    def __init__(
        self,
        ipsec_auth_alg: str = None,
        ipsec_enc_alg: str = None,
        ipsec_lifetime: int = None,
        ipsec_pfs: str = None,
    ):
        # The IPsec authentication algorithm.
        self.ipsec_auth_alg = ipsec_auth_alg
        # The IPsec encryption algorithm.
        self.ipsec_enc_alg = ipsec_enc_alg
        # The IPsec lifetime. Unit: seconds.
        self.ipsec_lifetime = ipsec_lifetime
        # The IPsec DH group.
        self.ipsec_pfs = ipsec_pfs

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ipsec_auth_alg is not None:
            result['IpsecAuthAlg'] = self.ipsec_auth_alg

        if self.ipsec_enc_alg is not None:
            result['IpsecEncAlg'] = self.ipsec_enc_alg

        if self.ipsec_lifetime is not None:
            result['IpsecLifetime'] = self.ipsec_lifetime

        if self.ipsec_pfs is not None:
            result['IpsecPfs'] = self.ipsec_pfs

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IpsecAuthAlg') is not None:
            self.ipsec_auth_alg = m.get('IpsecAuthAlg')

        if m.get('IpsecEncAlg') is not None:
            self.ipsec_enc_alg = m.get('IpsecEncAlg')

        if m.get('IpsecLifetime') is not None:
            self.ipsec_lifetime = m.get('IpsecLifetime')

        if m.get('IpsecPfs') is not None:
            self.ipsec_pfs = m.get('IpsecPfs')

        return self

class ModifyVpnAttachmentAttributeResponseBodyTunnelOptionsSpecificationTunnelIkeConfig(DaraModel):
    def __init__(
        self,
        ike_auth_alg: str = None,
        ike_enc_alg: str = None,
        ike_lifetime: int = None,
        ike_mode: str = None,
        ike_pfs: str = None,
        ike_version: str = None,
        local_id: str = None,
        psk: str = None,
        remote_id: str = None,
    ):
        # The IKE authentication algorithm.
        self.ike_auth_alg = ike_auth_alg
        # The IKE encryption algorithm.
        self.ike_enc_alg = ike_enc_alg
        # The IKE lifetime. Unit: seconds.
        self.ike_lifetime = ike_lifetime
        # The IKE negotiation mode. Valid values:
        # - **main**: Main mode. This mode provides high security during negotiations.
        # - **aggressive**: Aggressive mode. This mode accelerates negotiations and provides a higher success rate.
        self.ike_mode = ike_mode
        # The IKE Diffie-Hellman (DH) group.
        self.ike_pfs = ike_pfs
        # The IKE protocol version.
        self.ike_version = ike_version
        # The identifier on the Alibaba Cloud side of the tunnel.
        self.local_id = local_id
        # The pre-shared key.
        self.psk = psk
        # The identifier on the peer side of the tunnel.
        self.remote_id = remote_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ike_auth_alg is not None:
            result['IkeAuthAlg'] = self.ike_auth_alg

        if self.ike_enc_alg is not None:
            result['IkeEncAlg'] = self.ike_enc_alg

        if self.ike_lifetime is not None:
            result['IkeLifetime'] = self.ike_lifetime

        if self.ike_mode is not None:
            result['IkeMode'] = self.ike_mode

        if self.ike_pfs is not None:
            result['IkePfs'] = self.ike_pfs

        if self.ike_version is not None:
            result['IkeVersion'] = self.ike_version

        if self.local_id is not None:
            result['LocalId'] = self.local_id

        if self.psk is not None:
            result['Psk'] = self.psk

        if self.remote_id is not None:
            result['RemoteId'] = self.remote_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IkeAuthAlg') is not None:
            self.ike_auth_alg = m.get('IkeAuthAlg')

        if m.get('IkeEncAlg') is not None:
            self.ike_enc_alg = m.get('IkeEncAlg')

        if m.get('IkeLifetime') is not None:
            self.ike_lifetime = m.get('IkeLifetime')

        if m.get('IkeMode') is not None:
            self.ike_mode = m.get('IkeMode')

        if m.get('IkePfs') is not None:
            self.ike_pfs = m.get('IkePfs')

        if m.get('IkeVersion') is not None:
            self.ike_version = m.get('IkeVersion')

        if m.get('LocalId') is not None:
            self.local_id = m.get('LocalId')

        if m.get('Psk') is not None:
            self.psk = m.get('Psk')

        if m.get('RemoteId') is not None:
            self.remote_id = m.get('RemoteId')

        return self

class ModifyVpnAttachmentAttributeResponseBodyTunnelOptionsSpecificationTunnelBgpConfig(DaraModel):
    def __init__(
        self,
        local_asn: int = None,
        local_bgp_ip: str = None,
        local_bgp_ipv_6: str = None,
        peer_asn: int = None,
        peer_bgp_ip: str = None,
        peer_bgp_ipv_6: str = None,
        tunnel_cidr: str = None,
        tunnel_ipv_6cidr: str = None,
    ):
        # The autonomous system number (ASN) on the Alibaba Cloud side of the tunnel.
        self.local_asn = local_asn
        # The BGP IP address on the Alibaba Cloud side of the tunnel.
        self.local_bgp_ip = local_bgp_ip
        # The local BGP IPv6 address. It must be within the TunnelIpv6Cidr block.
        self.local_bgp_ipv_6 = local_bgp_ipv_6
        # The autonomous system number on the peer side of the tunnel.
        self.peer_asn = peer_asn
        # The BGP IP address on the peer side of the tunnel.
        self.peer_bgp_ip = peer_bgp_ip
        # The peer BGP IPv6 address. It must be within the TunnelIpv6Cidr block.
        self.peer_bgp_ipv_6 = peer_bgp_ipv_6
        # The BGP CIDR block of the tunnel.
        self.tunnel_cidr = tunnel_cidr
        # The inner IPv6 CIDR block of the BGP tunnel. It must be a /126 subnet within the fd00::/8 range.
        self.tunnel_ipv_6cidr = tunnel_ipv_6cidr

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.local_asn is not None:
            result['LocalAsn'] = self.local_asn

        if self.local_bgp_ip is not None:
            result['LocalBgpIp'] = self.local_bgp_ip

        if self.local_bgp_ipv_6 is not None:
            result['LocalBgpIpv6'] = self.local_bgp_ipv_6

        if self.peer_asn is not None:
            result['PeerAsn'] = self.peer_asn

        if self.peer_bgp_ip is not None:
            result['PeerBgpIp'] = self.peer_bgp_ip

        if self.peer_bgp_ipv_6 is not None:
            result['PeerBgpIpv6'] = self.peer_bgp_ipv_6

        if self.tunnel_cidr is not None:
            result['TunnelCidr'] = self.tunnel_cidr

        if self.tunnel_ipv_6cidr is not None:
            result['TunnelIpv6Cidr'] = self.tunnel_ipv_6cidr

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('LocalAsn') is not None:
            self.local_asn = m.get('LocalAsn')

        if m.get('LocalBgpIp') is not None:
            self.local_bgp_ip = m.get('LocalBgpIp')

        if m.get('LocalBgpIpv6') is not None:
            self.local_bgp_ipv_6 = m.get('LocalBgpIpv6')

        if m.get('PeerAsn') is not None:
            self.peer_asn = m.get('PeerAsn')

        if m.get('PeerBgpIp') is not None:
            self.peer_bgp_ip = m.get('PeerBgpIp')

        if m.get('PeerBgpIpv6') is not None:
            self.peer_bgp_ipv_6 = m.get('PeerBgpIpv6')

        if m.get('TunnelCidr') is not None:
            self.tunnel_cidr = m.get('TunnelCidr')

        if m.get('TunnelIpv6Cidr') is not None:
            self.tunnel_ipv_6cidr = m.get('TunnelIpv6Cidr')

        return self

class ModifyVpnAttachmentAttributeResponseBodyIpsecConfig(DaraModel):
    def __init__(
        self,
        ipsec_auth_alg: str = None,
        ipsec_enc_alg: str = None,
        ipsec_lifetime: int = None,
        ipsec_pfs: str = None,
    ):
        # The authentication algorithm used in Phase 2 negotiations.
        self.ipsec_auth_alg = ipsec_auth_alg
        # The encryption algorithm used in Phase 2 negotiations.
        self.ipsec_enc_alg = ipsec_enc_alg
        # The lifetime of the SA established in Phase 2 negotiations. Unit: seconds.
        self.ipsec_lifetime = ipsec_lifetime
        # The Diffie-Hellman key exchange algorithm used in Phase 2 negotiations.
        self.ipsec_pfs = ipsec_pfs

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ipsec_auth_alg is not None:
            result['IpsecAuthAlg'] = self.ipsec_auth_alg

        if self.ipsec_enc_alg is not None:
            result['IpsecEncAlg'] = self.ipsec_enc_alg

        if self.ipsec_lifetime is not None:
            result['IpsecLifetime'] = self.ipsec_lifetime

        if self.ipsec_pfs is not None:
            result['IpsecPfs'] = self.ipsec_pfs

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IpsecAuthAlg') is not None:
            self.ipsec_auth_alg = m.get('IpsecAuthAlg')

        if m.get('IpsecEncAlg') is not None:
            self.ipsec_enc_alg = m.get('IpsecEncAlg')

        if m.get('IpsecLifetime') is not None:
            self.ipsec_lifetime = m.get('IpsecLifetime')

        if m.get('IpsecPfs') is not None:
            self.ipsec_pfs = m.get('IpsecPfs')

        return self

class ModifyVpnAttachmentAttributeResponseBodyIkeConfig(DaraModel):
    def __init__(
        self,
        ike_auth_alg: str = None,
        ike_enc_alg: str = None,
        ike_lifetime: int = None,
        ike_mode: str = None,
        ike_pfs: str = None,
        ike_version: str = None,
        local_id: str = None,
        psk: str = None,
        remote_id: str = None,
    ):
        # The authentication algorithm used in Phase 1 negotiations.
        self.ike_auth_alg = ike_auth_alg
        # The encryption algorithm used in Phase 1 negotiations.
        self.ike_enc_alg = ike_enc_alg
        # The lifetime of the security association (SA) established in Phase 1 negotiations. Unit: seconds.
        self.ike_lifetime = ike_lifetime
        # The Internet Key Exchange (IKE) negotiation mode. Valid values:
        # - **main**: Main mode. This mode provides high security during negotiations.
        # - **aggressive**: Aggressive mode. This mode accelerates negotiations and provides a higher success rate.
        self.ike_mode = ike_mode
        # The Diffie-Hellman key exchange algorithm used in Phase 1 negotiations.
        self.ike_pfs = ike_pfs
        # The IKE protocol version. Valid values:
        # - **ikev1**
        # - **ikev2**
        # Compared with IKEv1, IKEv2 simplifies the SA negotiation process and provides better support for multi-CIDR block scenarios.
        self.ike_version = ike_version
        # The identifier of the Alibaba Cloud side of the IPsec-VPN connection.
        self.local_id = local_id
        # The pre-shared key used for authentication between the Alibaba Cloud side of the IPsec-VPN connection and the data center.
        # > The pre-shared key on the IPsec-VPN connection side must be the same as the authentication key on the data center side. Otherwise, the connection between the data center and the VPN gateway cannot be established.
        self.psk = psk
        # The identifier of the data center side of the IPsec-VPN connection.
        self.remote_id = remote_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ike_auth_alg is not None:
            result['IkeAuthAlg'] = self.ike_auth_alg

        if self.ike_enc_alg is not None:
            result['IkeEncAlg'] = self.ike_enc_alg

        if self.ike_lifetime is not None:
            result['IkeLifetime'] = self.ike_lifetime

        if self.ike_mode is not None:
            result['IkeMode'] = self.ike_mode

        if self.ike_pfs is not None:
            result['IkePfs'] = self.ike_pfs

        if self.ike_version is not None:
            result['IkeVersion'] = self.ike_version

        if self.local_id is not None:
            result['LocalId'] = self.local_id

        if self.psk is not None:
            result['Psk'] = self.psk

        if self.remote_id is not None:
            result['RemoteId'] = self.remote_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IkeAuthAlg') is not None:
            self.ike_auth_alg = m.get('IkeAuthAlg')

        if m.get('IkeEncAlg') is not None:
            self.ike_enc_alg = m.get('IkeEncAlg')

        if m.get('IkeLifetime') is not None:
            self.ike_lifetime = m.get('IkeLifetime')

        if m.get('IkeMode') is not None:
            self.ike_mode = m.get('IkeMode')

        if m.get('IkePfs') is not None:
            self.ike_pfs = m.get('IkePfs')

        if m.get('IkeVersion') is not None:
            self.ike_version = m.get('IkeVersion')

        if m.get('LocalId') is not None:
            self.local_id = m.get('LocalId')

        if m.get('Psk') is not None:
            self.psk = m.get('Psk')

        if m.get('RemoteId') is not None:
            self.remote_id = m.get('RemoteId')

        return self

