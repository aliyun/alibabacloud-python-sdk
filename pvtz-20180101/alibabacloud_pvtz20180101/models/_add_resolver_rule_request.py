# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_pvtz20180101 import models as main_models
from darabonba.model import DaraModel

class AddResolverRuleRequest(DaraModel):
    def __init__(
        self,
        edge_dns_clusters: List[main_models.AddResolverRuleRequestEdgeDnsClusters] = None,
        endpoint_id: str = None,
        forward_ip: List[main_models.AddResolverRuleRequestForwardIp] = None,
        lang: str = None,
        name: str = None,
        type: str = None,
        vpcs: List[main_models.AddResolverRuleRequestVpcs] = None,
        zone_name: str = None,
    ):
        # The list of self-managed DNS clusters associated with the forwarding rule.
        self.edge_dns_clusters = edge_dns_clusters
        # The ID of the outbound endpoint. The outbound endpoint is used to forward DNS query traffic to the IP addresses specified in the destination IP address list.
        self.endpoint_id = endpoint_id
        # The IP addresses and ports of the external DNS system. The IP addresses and ports of the destination servers to which DNS query traffic is forwarded. You can specify up to **6** IP addresses and ports. Both private and private IP addresses are supported.
        # > If the external DNS server you specify uses a private IP address and the ECS instances in the VPC of the outbound endpoint do not have private IP addresses, activate a NAT gateway and configure SNAT entries for the VPC NAT gateway.
        # 
        # This parameter is required.
        self.forward_ip = forward_ip
        # The language of the response. Valid values:
        # 
        # - zh: Chinese.
        # 
        # - en: English.
        # 
        # Default value: en.
        self.lang = lang
        # The name of the forwarding rule. Specify a name based on your business requirements and the business meaning.
        self.name = name
        # The type of the forwarding rule. Valid values:
        # - OUTBOUND: Forwards DNS queries to external IP addresses. Currently, this is the only supported value.
        # > You cannot change this value after the forwarding rule is created.
        self.type = type
        # The list of VPCs associated with the forwarding rule.
        self.vpcs = vpcs
        # The domain name (zone) for which DNS resolution requests need to be forwarded.
        # 
        # > You cannot change this value after the forwarding rule is created.
        # 
        # This parameter is required.
        self.zone_name = zone_name

    def validate(self):
        if self.edge_dns_clusters:
            for v1 in self.edge_dns_clusters:
                 if v1:
                    v1.validate()
        if self.forward_ip:
            for v1 in self.forward_ip:
                 if v1:
                    v1.validate()
        if self.vpcs:
            for v1 in self.vpcs:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['EdgeDnsClusters'] = []
        if self.edge_dns_clusters is not None:
            for k1 in self.edge_dns_clusters:
                result['EdgeDnsClusters'].append(k1.to_map() if k1 else None)

        if self.endpoint_id is not None:
            result['EndpointId'] = self.endpoint_id

        result['ForwardIp'] = []
        if self.forward_ip is not None:
            for k1 in self.forward_ip:
                result['ForwardIp'].append(k1.to_map() if k1 else None)

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.name is not None:
            result['Name'] = self.name

        if self.type is not None:
            result['Type'] = self.type

        result['Vpcs'] = []
        if self.vpcs is not None:
            for k1 in self.vpcs:
                result['Vpcs'].append(k1.to_map() if k1 else None)

        if self.zone_name is not None:
            result['ZoneName'] = self.zone_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.edge_dns_clusters = []
        if m.get('EdgeDnsClusters') is not None:
            for k1 in m.get('EdgeDnsClusters'):
                temp_model = main_models.AddResolverRuleRequestEdgeDnsClusters()
                self.edge_dns_clusters.append(temp_model.from_map(k1))

        if m.get('EndpointId') is not None:
            self.endpoint_id = m.get('EndpointId')

        self.forward_ip = []
        if m.get('ForwardIp') is not None:
            for k1 in m.get('ForwardIp'):
                temp_model = main_models.AddResolverRuleRequestForwardIp()
                self.forward_ip.append(temp_model.from_map(k1))

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        self.vpcs = []
        if m.get('Vpcs') is not None:
            for k1 in m.get('Vpcs'):
                temp_model = main_models.AddResolverRuleRequestVpcs()
                self.vpcs.append(temp_model.from_map(k1))

        if m.get('ZoneName') is not None:
            self.zone_name = m.get('ZoneName')

        return self

class AddResolverRuleRequestVpcs(DaraModel):
    def __init__(
        self,
        region_id: str = None,
        vpc_id: str = None,
        vpc_type: str = None,
        vpc_user_id: int = None,
    ):
        # The ID of the region where the VPC resides.
        self.region_id = region_id
        # The ID of the VPC.
        self.vpc_id = vpc_id
        # The type of the VPC.
        self.vpc_type = vpc_type
        # The ID of the user to which the VPC belongs.
        self.vpc_user_id = vpc_user_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        if self.vpc_type is not None:
            result['VpcType'] = self.vpc_type

        if self.vpc_user_id is not None:
            result['VpcUserId'] = self.vpc_user_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        if m.get('VpcType') is not None:
            self.vpc_type = m.get('VpcType')

        if m.get('VpcUserId') is not None:
            self.vpc_user_id = m.get('VpcUserId')

        return self

class AddResolverRuleRequestForwardIp(DaraModel):
    def __init__(
        self,
        ip: str = None,
        port: int = None,
    ):
        # The IP address of the forwarding destination.
        # > IP addresses in the following CIDR blocks are reserved for the system and cannot be configured as IP addresses of the external DNS system: 100.100.2.136 to 100.100.2.138, and 100.100.2.116 to 100.100.2.118.
        # 
        # This parameter is required.
        self.ip = ip
        # The port number of the forwarding destination.
        # 
        # This parameter is required.
        self.port = port

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ip is not None:
            result['Ip'] = self.ip

        if self.port is not None:
            result['Port'] = self.port

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Ip') is not None:
            self.ip = m.get('Ip')

        if m.get('Port') is not None:
            self.port = m.get('Port')

        return self

class AddResolverRuleRequestEdgeDnsClusters(DaraModel):
    def __init__(
        self,
        cluster_id: str = None,
    ):
        # The ID of the self-managed DNS cluster.
        self.cluster_id = cluster_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cluster_id is not None:
            result['ClusterId'] = self.cluster_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClusterId') is not None:
            self.cluster_id = m.get('ClusterId')

        return self

