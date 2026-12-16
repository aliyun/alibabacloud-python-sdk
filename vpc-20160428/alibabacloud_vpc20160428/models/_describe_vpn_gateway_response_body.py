# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_vpc20160428 import models as main_models
from darabonba.model import DaraModel

class DescribeVpnGatewayResponseBody(DaraModel):
    def __init__(
        self,
        auto_propagate: bool = None,
        business_status: str = None,
        charge_type: str = None,
        create_time: int = None,
        description: str = None,
        disaster_recovery_internet_ip: str = None,
        disaster_recovery_vswitch_id: str = None,
        enable_bgp: bool = None,
        end_time: int = None,
        eni_instance_ids: main_models.DescribeVpnGatewayResponseBodyEniInstanceIds = None,
        gateway_type: str = None,
        internet_ip: str = None,
        ipsec_vpn: str = None,
        name: str = None,
        network_type: str = None,
        request_id: str = None,
        reservation_data: main_models.DescribeVpnGatewayResponseBodyReservationData = None,
        resource_group_id: str = None,
        spec: str = None,
        ssl_max_connections: int = None,
        ssl_vpn: str = None,
        ssl_vpn_internet_ip: str = None,
        status: str = None,
        tag: str = None,
        tags: main_models.DescribeVpnGatewayResponseBodyTags = None,
        v_switch_id: str = None,
        vpc_id: str = None,
        vpn_gateway_id: str = None,
        vpn_type: str = None,
    ):
        # Specifies whether the automatic propagation feature for routing is enabled for the VPN gateway. Valid values:
        # 
        # - **true**: enabled.
        # 
        # - **false**: disabled.
        self.auto_propagate = auto_propagate
        # The payment status of the VPN gateway. Valid values:
        # 
        # - **Normal**: normal.
        # 
        # - **FinancialLocked**: locked due to overdue payment.
        self.business_status = business_status
        # The billing method. Valid values:
        # 
        # <props="intl">**POSTPAY**: pay-as-you-go billing method.
        # 
        # <props="partner">**POSTPAY**: pay-as-you-go billing method.
        # 
        # <props="china">**Prepay**: subscription.
        self.charge_type = charge_type
        # The timestamp of when the VPN gateway was created. Unit: milliseconds.
        # 
        # The timestamp follows the UNIX time format, which indicates the number of milliseconds that have elapsed since January 1, 1970, 00:00:00 UTC.
        self.create_time = create_time
        # The description of the VPN gateway.
        self.description = description
        # The second IP address assigned by the system to the VPN gateway for creating IPsec-VPN connections.
        # 
        # This parameter is returned only for VPN gateways that support dual-tunnel IPsec-VPN connections.
        self.disaster_recovery_internet_ip = disaster_recovery_internet_ip
        # The ID of the second vSwitch associated with the VPN gateway.
        # 
        # This parameter is returned only for VPN gateways that support dual-tunnel IPsec-VPN connections.
        self.disaster_recovery_vswitch_id = disaster_recovery_vswitch_id
        # The enabling status of the BGP feature for the VPN gateway. Valid values:
        # 
        # - **true**: enabled.
        # 
        # - **false**: disabled.
        self.enable_bgp = enable_bgp
        # The timestamp of when the VPN gateway expires. Unit: milliseconds.
        # 
        # The timestamp follows the UNIX time format, which indicates the number of milliseconds that have elapsed since January 1, 1970, 00:00:00 UTC.
        self.end_time = end_time
        self.eni_instance_ids = eni_instance_ids
        # The type of the VPN gateway. Valid values:
        # - **Traditional**: traditional VPN gateway, which supports both IPsec and SSL features.
        # - **Enhanced.SiteToSite**: enhanced site-to-cloud VPN gateway, which supports only the IPsec feature.
        self.gateway_type = gateway_type
        # - If the VPN gateway supports single-tunnel IPsec-VPN connections, this parameter indicates the IP address of the VPN gateway, which can be used to create IPsec-VPN or SSL-VPN connections.
        # 
        # - If the VPN gateway supports dual-tunnel IPsec-VPN connections, this parameter indicates the first IP address used to create IPsec-VPN connections. It cannot be used to create SSL-VPN connections.
        # 
        #     If the VPN gateway supports dual-tunnel IPsec-VPN connections, the system assigns two IPsec addresses to the VPN gateway for creating dual-tunnel IPsec-VPN connections.
        self.internet_ip = internet_ip
        # Specifies whether the IPsec-VPN feature is enabled. Valid values:
        # 
        # - **enable**: enabled.
        # 
        # - **disable**: disabled.
        self.ipsec_vpn = ipsec_vpn
        # The name of the VPN gateway.
        self.name = name
        # The network type of the VPN gateway. Valid values:
        # 
        # - **public**: Internet-public VPN gateway.
        # - **private**: internal-public VPN gateway.
        self.network_type = network_type
        # The request ID.
        self.request_id = request_id
        # The data of orders that have not taken effect.
        # 
        # >This parameter is returned only when **IncludeReservationData** is set to **true**.
        self.reservation_data = reservation_data
        # The ID of the resource group to which the VPN gateway belongs.
        # 
        # You can call the [ListResourceGroups](https://help.aliyun.com/document_detail/158855.html) operation to query resource group information.
        self.resource_group_id = resource_group_id
        # The bandwidth specification of the VPN gateway. Unit: Mbit/s.
        self.spec = spec
        # The maximum number of concurrent SSL-VPN connections.
        self.ssl_max_connections = ssl_max_connections
        # The enabling status of the SSL-VPN feature. Valid values:
        # 
        # - **enable**: enabled.
        # 
        # - **disable**: disabled.
        self.ssl_vpn = ssl_vpn
        # The IP address of the SSL-VPN connection.
        # 
        # This parameter is returned only when the SSL-VPN feature is enabled for a VPN gateway instance of the public network type that supports creating dual-tunnel pattern IPsec-VPN connections.
        self.ssl_vpn_internet_ip = ssl_vpn_internet_ip
        # The status of the VPN gateway. Valid values:
        # 
        # - **init**: initializing.
        # 
        # - **provisioning**: preparing.
        # 
        # - **active**: running.
        # 
        # - **updating**: updating.
        # 
        # - **deleting**: deleting.
        self.status = status
        # The system-generated labels of the VPN gateway.
        # 
        # - **VpnEnableBgp**: specifies whether the VPN gateway supports the BGP feature.
        #     - **true**: supported.
        #     - **false**: not supported.
        # - **VisuallySsl**: specifies whether the VPN gateway supports viewing the connection information of SSL clients.
        #     - **true**: supported.
        #     - **false**: not supported.
        # - **PbrPriority**: specifies whether the VPN gateway supports configuring policy priority for policy-based routing.
        #     - **true**: supported.
        #     - **false**: not supported.
        # - **VpnNewImage**: specifies whether the VPN gateway is a new-type VPN gateway.
        #     - **true**: yes.
        #     - **false**: no.
        # - **description**: the description of the VPN gateway, for internal system use only.
        # - **VpnVersion**: the version number of the VPN gateway.
        # - **IDaaSNewVersion**: specifies whether the VPN gateway supports attaching an EIAM 2.0 instance.
        #     - **true**: supported.
        #     - **false**: not supported.
        self.tag = tag
        self.tags = tags
        # The ID of the vSwitch to which the VPN gateway belongs.
        self.v_switch_id = v_switch_id
        # The ID of the VPC to which the VPN gateway belongs.
        self.vpc_id = vpc_id
        # The instance ID of the VPN gateway.
        self.vpn_gateway_id = vpn_gateway_id
        # <props="intl">The type of the VPN gateway. Valid value: **Normal**, which indicates a standard VPN gateway.
        # 
        # <props="china">
        # 
        # The type of the VPN gateway. Valid values:
        # 
        # - **Normal**: standard VPN gateway.
        # 
        # - **NationalStandard**: National Standard VPN gateway.
        self.vpn_type = vpn_type

    def validate(self):
        if self.eni_instance_ids:
            self.eni_instance_ids.validate()
        if self.reservation_data:
            self.reservation_data.validate()
        if self.tags:
            self.tags.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auto_propagate is not None:
            result['AutoPropagate'] = self.auto_propagate

        if self.business_status is not None:
            result['BusinessStatus'] = self.business_status

        if self.charge_type is not None:
            result['ChargeType'] = self.charge_type

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.description is not None:
            result['Description'] = self.description

        if self.disaster_recovery_internet_ip is not None:
            result['DisasterRecoveryInternetIp'] = self.disaster_recovery_internet_ip

        if self.disaster_recovery_vswitch_id is not None:
            result['DisasterRecoveryVSwitchId'] = self.disaster_recovery_vswitch_id

        if self.enable_bgp is not None:
            result['EnableBgp'] = self.enable_bgp

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.eni_instance_ids is not None:
            result['EniInstanceIds'] = self.eni_instance_ids.to_map()

        if self.gateway_type is not None:
            result['GatewayType'] = self.gateway_type

        if self.internet_ip is not None:
            result['InternetIp'] = self.internet_ip

        if self.ipsec_vpn is not None:
            result['IpsecVpn'] = self.ipsec_vpn

        if self.name is not None:
            result['Name'] = self.name

        if self.network_type is not None:
            result['NetworkType'] = self.network_type

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.reservation_data is not None:
            result['ReservationData'] = self.reservation_data.to_map()

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.spec is not None:
            result['Spec'] = self.spec

        if self.ssl_max_connections is not None:
            result['SslMaxConnections'] = self.ssl_max_connections

        if self.ssl_vpn is not None:
            result['SslVpn'] = self.ssl_vpn

        if self.ssl_vpn_internet_ip is not None:
            result['SslVpnInternetIp'] = self.ssl_vpn_internet_ip

        if self.status is not None:
            result['Status'] = self.status

        if self.tag is not None:
            result['Tag'] = self.tag

        if self.tags is not None:
            result['Tags'] = self.tags.to_map()

        if self.v_switch_id is not None:
            result['VSwitchId'] = self.v_switch_id

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        if self.vpn_gateway_id is not None:
            result['VpnGatewayId'] = self.vpn_gateway_id

        if self.vpn_type is not None:
            result['VpnType'] = self.vpn_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AutoPropagate') is not None:
            self.auto_propagate = m.get('AutoPropagate')

        if m.get('BusinessStatus') is not None:
            self.business_status = m.get('BusinessStatus')

        if m.get('ChargeType') is not None:
            self.charge_type = m.get('ChargeType')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DisasterRecoveryInternetIp') is not None:
            self.disaster_recovery_internet_ip = m.get('DisasterRecoveryInternetIp')

        if m.get('DisasterRecoveryVSwitchId') is not None:
            self.disaster_recovery_vswitch_id = m.get('DisasterRecoveryVSwitchId')

        if m.get('EnableBgp') is not None:
            self.enable_bgp = m.get('EnableBgp')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('EniInstanceIds') is not None:
            temp_model = main_models.DescribeVpnGatewayResponseBodyEniInstanceIds()
            self.eni_instance_ids = temp_model.from_map(m.get('EniInstanceIds'))

        if m.get('GatewayType') is not None:
            self.gateway_type = m.get('GatewayType')

        if m.get('InternetIp') is not None:
            self.internet_ip = m.get('InternetIp')

        if m.get('IpsecVpn') is not None:
            self.ipsec_vpn = m.get('IpsecVpn')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('NetworkType') is not None:
            self.network_type = m.get('NetworkType')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('ReservationData') is not None:
            temp_model = main_models.DescribeVpnGatewayResponseBodyReservationData()
            self.reservation_data = temp_model.from_map(m.get('ReservationData'))

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('Spec') is not None:
            self.spec = m.get('Spec')

        if m.get('SslMaxConnections') is not None:
            self.ssl_max_connections = m.get('SslMaxConnections')

        if m.get('SslVpn') is not None:
            self.ssl_vpn = m.get('SslVpn')

        if m.get('SslVpnInternetIp') is not None:
            self.ssl_vpn_internet_ip = m.get('SslVpnInternetIp')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Tag') is not None:
            self.tag = m.get('Tag')

        if m.get('Tags') is not None:
            temp_model = main_models.DescribeVpnGatewayResponseBodyTags()
            self.tags = temp_model.from_map(m.get('Tags'))

        if m.get('VSwitchId') is not None:
            self.v_switch_id = m.get('VSwitchId')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        if m.get('VpnGatewayId') is not None:
            self.vpn_gateway_id = m.get('VpnGatewayId')

        if m.get('VpnType') is not None:
            self.vpn_type = m.get('VpnType')

        return self

class DescribeVpnGatewayResponseBodyTags(DaraModel):
    def __init__(
        self,
        tag: List[main_models.DescribeVpnGatewayResponseBodyTagsTag] = None,
    ):
        self.tag = tag

    def validate(self):
        if self.tag:
            for v1 in self.tag:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Tag'] = []
        if self.tag is not None:
            for k1 in self.tag:
                result['Tag'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.tag = []
        if m.get('Tag') is not None:
            for k1 in m.get('Tag'):
                temp_model = main_models.DescribeVpnGatewayResponseBodyTagsTag()
                self.tag.append(temp_model.from_map(k1))

        return self

class DescribeVpnGatewayResponseBodyTagsTag(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        self.key = key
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

class DescribeVpnGatewayResponseBodyReservationData(DaraModel):
    def __init__(
        self,
        reservation_end_time: str = None,
        reservation_ipsec: str = None,
        reservation_max_connections: int = None,
        reservation_order_type: str = None,
        reservation_spec: str = None,
        reservation_ssl: str = None,
        status: str = None,
    ):
        # If the order type is **TEMP_UPGRADE** (temporary upgrade), this parameter indicates the time when the temporary upgrade is rolled back.
        # 
        # If the order type is **RENEWCHANGE** (renewal with specification change) or **RENEW** (renewal), this parameter indicates the time when the renewal or renewal with specification change takes effect.
        # 
        # The time follows the ISO 8601 standard in the yyyy-MM-ddTHH:mm:ssZ format. The time is displayed in UTC.
        self.reservation_end_time = reservation_end_time
        # The enabling status of the IPsec-VPN feature for the order that has not taken effect. Valid values:
        # 
        # - **enable**: enabled.
        # 
        # - **disable**: disabled.
        self.reservation_ipsec = reservation_ipsec
        # The maximum number of concurrent SSL-VPN connections for the order that has not taken effect.
        self.reservation_max_connections = reservation_max_connections
        # The type of the order that has not taken effect. Valid values:
        # 
        # - **RENEWCHANGE**: renewal with specification change.
        # 
        # - **TEMP_UPGRADE**: temporary upgrade.
        # 
        # - **RENEW**: renewal.
        self.reservation_order_type = reservation_order_type
        # The bandwidth specification of the order that has not taken effect. Unit: Mbit/s.
        self.reservation_spec = reservation_spec
        # The enabling status of the SSL-VPN feature for the order that has not taken effect. Valid values:
        # 
        # - **enable**: enabled.
        # 
        # - **disable**: disabled.
        self.reservation_ssl = reservation_ssl
        # The status of the order that has not taken effect. Valid values:
        # 
        # - **1**: The renewal or renewal with specification change order has not taken effect.
        # 
        # - **2**: The temporary upgrade order has taken effect. After the restoration time is reached, the system restores the specifications of the VPN gateway to the specifications before the temporary upgrade. In this case, **ReservationIpsec**, **ReservationMaxConnections**, **ReservationSpec**, and **ReservationSsl** indicate the specifications of the VPN gateway before the temporary upgrade.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.reservation_end_time is not None:
            result['ReservationEndTime'] = self.reservation_end_time

        if self.reservation_ipsec is not None:
            result['ReservationIpsec'] = self.reservation_ipsec

        if self.reservation_max_connections is not None:
            result['ReservationMaxConnections'] = self.reservation_max_connections

        if self.reservation_order_type is not None:
            result['ReservationOrderType'] = self.reservation_order_type

        if self.reservation_spec is not None:
            result['ReservationSpec'] = self.reservation_spec

        if self.reservation_ssl is not None:
            result['ReservationSsl'] = self.reservation_ssl

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ReservationEndTime') is not None:
            self.reservation_end_time = m.get('ReservationEndTime')

        if m.get('ReservationIpsec') is not None:
            self.reservation_ipsec = m.get('ReservationIpsec')

        if m.get('ReservationMaxConnections') is not None:
            self.reservation_max_connections = m.get('ReservationMaxConnections')

        if m.get('ReservationOrderType') is not None:
            self.reservation_order_type = m.get('ReservationOrderType')

        if m.get('ReservationSpec') is not None:
            self.reservation_spec = m.get('ReservationSpec')

        if m.get('ReservationSsl') is not None:
            self.reservation_ssl = m.get('ReservationSsl')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

class DescribeVpnGatewayResponseBodyEniInstanceIds(DaraModel):
    def __init__(
        self,
        eni_instance_id: List[str] = None,
    ):
        self.eni_instance_id = eni_instance_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.eni_instance_id is not None:
            result['EniInstanceId'] = self.eni_instance_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EniInstanceId') is not None:
            self.eni_instance_id = m.get('EniInstanceId')

        return self

