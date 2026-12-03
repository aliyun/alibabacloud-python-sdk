# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyInstanceRequest(DaraModel):
    def __init__(
        self,
        address_type: str = None,
        bandwidth: str = None,
        base_bandwidth: str = None,
        domain_count: str = None,
        edition_sale: str = None,
        function_version: str = None,
        instance_id: str = None,
        modify_type: str = None,
        normal_bandwidth: str = None,
        normal_qps: str = None,
        port_count: str = None,
        product_plan: str = None,
        product_type: str = None,
        service_bandwidth: str = None,
        service_partner: str = None,
    ):
        # The address type. Valid values:
        # - **Ipv4**: IPv4.
        # - **Ipv6**: IPv6.
        self.address_type = address_type
        # The burstable protection bandwidth in the Chinese mainland. Unit: Gbit/s.
        self.bandwidth = bandwidth
        # The basic protection bandwidth in the Chinese mainland. Unit: Gbit/s.
        self.base_bandwidth = base_bandwidth
        # The number of protected domain names.
        self.domain_count = domain_count
        # The mitigation plan in the Chinese mainland. Valid values:
        # 
        # - **coop**: indicates the Professional Edition of Anti-DDoS Pro or Anti-DDoS Premium in the Chinese mainland.
        # - **advance**: indicates the Premium Edition of Anti-DDoS Pro or Anti-DDoS Premium in the Chinese mainland.
        self.edition_sale = edition_sale
        # The feature edition. Valid values:
        # 
        # - **0**: Standard features.
        # - **1**: Enhanced features.
        self.function_version = function_version
        # The ID of the Anti-DDoS Pro or Anti-DDoS Premium instance.
        # > You can call the [DescribeInstanceIds](https://help.aliyun.com/document_detail/157459.html) operation to query the IDs of all Anti-DDoS Pro or Anti-DDoS Premium instances.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The type of specification change. Valid values:
        # - UPGRADE: Upgrade.
        # - DOWNGRADE: Downgrade.
        # 
        # This parameter is required.
        self.modify_type = modify_type
        # The clean bandwidth outside the Chinese mainland. Unit: Mbit/s.
        self.normal_bandwidth = normal_bandwidth
        # The clean queries per second (QPS). Unit: Mbit/s.
        self.normal_qps = normal_qps
        # The number of protected ports.
        self.port_count = port_count
        # The mitigation plan outside the Chinese mainland. Valid values:
        # 
        # - **0**: indicates the Insurance mitigation plan of Anti-DDoS Pro or Anti-DDoS Premium outside the Chinese mainland.
        # - **1**: indicates the Unlimited mitigation plan of Anti-DDoS Pro or Anti-DDoS Premium outside the Chinese mainland.
        # - **2**: indicates the acceleration line of Anti-DDoS Pro or Anti-DDoS Premium outside the Chinese mainland.
        # - **3**: indicates the secure acceleration line of Anti-DDoS Pro or Anti-DDoS Premium outside the Chinese mainland.
        self.product_plan = product_plan
        # The product type. Valid values:
        # 
        # - **ddoscoo**: indicates an upgrade or downgrade for an Anti-DDoS Pro or Anti-DDoS Premium instance in the Chinese mainland by using an Alibaba Cloud account on the China site.
        # - **ddoscoo_intl**: indicates an upgrade or downgrade for an Anti-DDoS Pro or Anti-DDoS Premium instance in the Chinese mainland by using an Alibaba Cloud account on the International site.
        # - **ddosDip**: indicates an upgrade or downgrade for an Anti-DDoS Pro or Anti-DDoS Premium instance outside the Chinese mainland by using an Alibaba Cloud account on the China site or International site.
        # 
        # This parameter is required.
        self.product_type = product_type
        # The clean bandwidth in the Chinese mainland. Unit: Mbit/s.
        self.service_bandwidth = service_bandwidth
        # The line resource of the instance in the Chinese mainland. Valid values:
        # 
        # - **coop-line-001**: indicates the 8-line BGP line for Anti-DDoS Pro or Anti-DDoS Premium in the Chinese mainland.
        self.service_partner = service_partner

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.address_type is not None:
            result['AddressType'] = self.address_type

        if self.bandwidth is not None:
            result['Bandwidth'] = self.bandwidth

        if self.base_bandwidth is not None:
            result['BaseBandwidth'] = self.base_bandwidth

        if self.domain_count is not None:
            result['DomainCount'] = self.domain_count

        if self.edition_sale is not None:
            result['EditionSale'] = self.edition_sale

        if self.function_version is not None:
            result['FunctionVersion'] = self.function_version

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.modify_type is not None:
            result['ModifyType'] = self.modify_type

        if self.normal_bandwidth is not None:
            result['NormalBandwidth'] = self.normal_bandwidth

        if self.normal_qps is not None:
            result['NormalQps'] = self.normal_qps

        if self.port_count is not None:
            result['PortCount'] = self.port_count

        if self.product_plan is not None:
            result['ProductPlan'] = self.product_plan

        if self.product_type is not None:
            result['ProductType'] = self.product_type

        if self.service_bandwidth is not None:
            result['ServiceBandwidth'] = self.service_bandwidth

        if self.service_partner is not None:
            result['ServicePartner'] = self.service_partner

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AddressType') is not None:
            self.address_type = m.get('AddressType')

        if m.get('Bandwidth') is not None:
            self.bandwidth = m.get('Bandwidth')

        if m.get('BaseBandwidth') is not None:
            self.base_bandwidth = m.get('BaseBandwidth')

        if m.get('DomainCount') is not None:
            self.domain_count = m.get('DomainCount')

        if m.get('EditionSale') is not None:
            self.edition_sale = m.get('EditionSale')

        if m.get('FunctionVersion') is not None:
            self.function_version = m.get('FunctionVersion')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('ModifyType') is not None:
            self.modify_type = m.get('ModifyType')

        if m.get('NormalBandwidth') is not None:
            self.normal_bandwidth = m.get('NormalBandwidth')

        if m.get('NormalQps') is not None:
            self.normal_qps = m.get('NormalQps')

        if m.get('PortCount') is not None:
            self.port_count = m.get('PortCount')

        if m.get('ProductPlan') is not None:
            self.product_plan = m.get('ProductPlan')

        if m.get('ProductType') is not None:
            self.product_type = m.get('ProductType')

        if m.get('ServiceBandwidth') is not None:
            self.service_bandwidth = m.get('ServiceBandwidth')

        if m.get('ServicePartner') is not None:
            self.service_partner = m.get('ServicePartner')

        return self

