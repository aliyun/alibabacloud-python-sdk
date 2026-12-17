# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_pvtz20180101 import models as main_models
from darabonba.model import DaraModel

class DescribeResolverRulesResponseBody(DaraModel):
    def __init__(
        self,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        rules: List[main_models.DescribeResolverRulesResponseBodyRules] = None,
        total_items: int = None,
        total_pages: int = None,
    ):
        # The current page number of the returned data.
        self.page_number = page_number
        # The number of entries returned per page.
        self.page_size = page_size
        # The unique request ID.
        self.request_id = request_id
        # The list of forwarding rules.
        self.rules = rules
        # The total number of entries.
        self.total_items = total_items
        # The total number of pages.
        self.total_pages = total_pages

    def validate(self):
        if self.rules:
            for v1 in self.rules:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        result['Rules'] = []
        if self.rules is not None:
            for k1 in self.rules:
                result['Rules'].append(k1.to_map() if k1 else None)

        if self.total_items is not None:
            result['TotalItems'] = self.total_items

        if self.total_pages is not None:
            result['TotalPages'] = self.total_pages

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        self.rules = []
        if m.get('Rules') is not None:
            for k1 in m.get('Rules'):
                temp_model = main_models.DescribeResolverRulesResponseBodyRules()
                self.rules.append(temp_model.from_map(k1))

        if m.get('TotalItems') is not None:
            self.total_items = m.get('TotalItems')

        if m.get('TotalPages') is not None:
            self.total_pages = m.get('TotalPages')

        return self

class DescribeResolverRulesResponseBodyRules(DaraModel):
    def __init__(
        self,
        bind_edge_dns_clusters: List[main_models.DescribeResolverRulesResponseBodyRulesBindEdgeDnsClusters] = None,
        bind_vpcs: List[main_models.DescribeResolverRulesResponseBodyRulesBindVpcs] = None,
        create_time: str = None,
        create_timestamp: int = None,
        endpoint_id: str = None,
        endpoint_name: str = None,
        forward_ips: List[main_models.DescribeResolverRulesResponseBodyRulesForwardIps] = None,
        id: str = None,
        name: str = None,
        priority_forward_configs: List[main_models.DescribeResolverRulesResponseBodyRulesPriorityForwardConfigs] = None,
        type: str = None,
        update_time: str = None,
        update_timestamp: int = None,
        zone_name: str = None,
    ):
        # The list of associated self-managed DNS clusters.
        self.bind_edge_dns_clusters = bind_edge_dns_clusters
        # The list of associated VPCs.
        self.bind_vpcs = bind_vpcs
        # The creation time. Format: yyyy-MM-dd HH:mm:ss.
        self.create_time = create_time
        # The creation timestamp.
        self.create_timestamp = create_timestamp
        # The ID of the endpoint.
        self.endpoint_id = endpoint_id
        # The name of the endpoint.
        self.endpoint_name = endpoint_name
        # The IP addresses and ports of the external DNS system. The IP addresses and ports of the destination servers to which DNS query traffic is forwarded.
        self.forward_ips = forward_ips
        # The ID of the forwarding rule.
        self.id = id
        # The name of the forwarding rule.
        self.name = name
        # The list of priority forwarding configurations.
        self.priority_forward_configs = priority_forward_configs
        # The type of the forwarding rule. Currently, only forwarding to external IP addresses is supported. Valid values:
        # 
        # OUTBOUND: Forward to external IP addresses.
        self.type = type
        # The update time. Format: yyyy-MM-dd HH:mm:ss.
        self.update_time = update_time
        # The update timestamp.
        self.update_timestamp = update_timestamp
        # The domain name (zone) for which resolution requests need to be forwarded.
        self.zone_name = zone_name

    def validate(self):
        if self.bind_edge_dns_clusters:
            for v1 in self.bind_edge_dns_clusters:
                 if v1:
                    v1.validate()
        if self.bind_vpcs:
            for v1 in self.bind_vpcs:
                 if v1:
                    v1.validate()
        if self.forward_ips:
            for v1 in self.forward_ips:
                 if v1:
                    v1.validate()
        if self.priority_forward_configs:
            for v1 in self.priority_forward_configs:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['BindEdgeDnsClusters'] = []
        if self.bind_edge_dns_clusters is not None:
            for k1 in self.bind_edge_dns_clusters:
                result['BindEdgeDnsClusters'].append(k1.to_map() if k1 else None)

        result['BindVpcs'] = []
        if self.bind_vpcs is not None:
            for k1 in self.bind_vpcs:
                result['BindVpcs'].append(k1.to_map() if k1 else None)

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.create_timestamp is not None:
            result['CreateTimestamp'] = self.create_timestamp

        if self.endpoint_id is not None:
            result['EndpointId'] = self.endpoint_id

        if self.endpoint_name is not None:
            result['EndpointName'] = self.endpoint_name

        result['ForwardIps'] = []
        if self.forward_ips is not None:
            for k1 in self.forward_ips:
                result['ForwardIps'].append(k1.to_map() if k1 else None)

        if self.id is not None:
            result['Id'] = self.id

        if self.name is not None:
            result['Name'] = self.name

        result['PriorityForwardConfigs'] = []
        if self.priority_forward_configs is not None:
            for k1 in self.priority_forward_configs:
                result['PriorityForwardConfigs'].append(k1.to_map() if k1 else None)

        if self.type is not None:
            result['Type'] = self.type

        if self.update_time is not None:
            result['UpdateTime'] = self.update_time

        if self.update_timestamp is not None:
            result['UpdateTimestamp'] = self.update_timestamp

        if self.zone_name is not None:
            result['ZoneName'] = self.zone_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.bind_edge_dns_clusters = []
        if m.get('BindEdgeDnsClusters') is not None:
            for k1 in m.get('BindEdgeDnsClusters'):
                temp_model = main_models.DescribeResolverRulesResponseBodyRulesBindEdgeDnsClusters()
                self.bind_edge_dns_clusters.append(temp_model.from_map(k1))

        self.bind_vpcs = []
        if m.get('BindVpcs') is not None:
            for k1 in m.get('BindVpcs'):
                temp_model = main_models.DescribeResolverRulesResponseBodyRulesBindVpcs()
                self.bind_vpcs.append(temp_model.from_map(k1))

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('CreateTimestamp') is not None:
            self.create_timestamp = m.get('CreateTimestamp')

        if m.get('EndpointId') is not None:
            self.endpoint_id = m.get('EndpointId')

        if m.get('EndpointName') is not None:
            self.endpoint_name = m.get('EndpointName')

        self.forward_ips = []
        if m.get('ForwardIps') is not None:
            for k1 in m.get('ForwardIps'):
                temp_model = main_models.DescribeResolverRulesResponseBodyRulesForwardIps()
                self.forward_ips.append(temp_model.from_map(k1))

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        self.priority_forward_configs = []
        if m.get('PriorityForwardConfigs') is not None:
            for k1 in m.get('PriorityForwardConfigs'):
                temp_model = main_models.DescribeResolverRulesResponseBodyRulesPriorityForwardConfigs()
                self.priority_forward_configs.append(temp_model.from_map(k1))

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('UpdateTime') is not None:
            self.update_time = m.get('UpdateTime')

        if m.get('UpdateTimestamp') is not None:
            self.update_timestamp = m.get('UpdateTimestamp')

        if m.get('ZoneName') is not None:
            self.zone_name = m.get('ZoneName')

        return self

class DescribeResolverRulesResponseBodyRulesPriorityForwardConfigs(DaraModel):
    def __init__(
        self,
        alidns_service_addresses: List[str] = None,
        custom_addresses: List[str] = None,
        enable_status: str = None,
        priority: int = None,
        protocol: str = None,
    ):
        # The list of DoH service addresses provided by Alibaba Cloud DNS.
        self.alidns_service_addresses = alidns_service_addresses
        # The list of custom DoH service addresses.
        self.custom_addresses = custom_addresses
        # The enabling status of the priority forwarding configuration.
        self.enable_status = enable_status
        # The priority of the priority forwarding configuration.
        self.priority = priority
        # The protocol used for priority forwarding.
        self.protocol = protocol

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alidns_service_addresses is not None:
            result['AlidnsServiceAddresses'] = self.alidns_service_addresses

        if self.custom_addresses is not None:
            result['CustomAddresses'] = self.custom_addresses

        if self.enable_status is not None:
            result['EnableStatus'] = self.enable_status

        if self.priority is not None:
            result['Priority'] = self.priority

        if self.protocol is not None:
            result['Protocol'] = self.protocol

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AlidnsServiceAddresses') is not None:
            self.alidns_service_addresses = m.get('AlidnsServiceAddresses')

        if m.get('CustomAddresses') is not None:
            self.custom_addresses = m.get('CustomAddresses')

        if m.get('EnableStatus') is not None:
            self.enable_status = m.get('EnableStatus')

        if m.get('Priority') is not None:
            self.priority = m.get('Priority')

        if m.get('Protocol') is not None:
            self.protocol = m.get('Protocol')

        return self

class DescribeResolverRulesResponseBodyRulesForwardIps(DaraModel):
    def __init__(
        self,
        ip: str = None,
        port: int = None,
    ):
        # The destination IP address for forwarding.
        self.ip = ip
        # The port number of the destination IP address for forwarding.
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

class DescribeResolverRulesResponseBodyRulesBindVpcs(DaraModel):
    def __init__(
        self,
        region_id: str = None,
        region_name: str = None,
        vpc_id: str = None,
        vpc_name: str = None,
        vpc_type: str = None,
        vpc_user_id: str = None,
    ):
        # The ID of the region to which the VPC belongs.
        self.region_id = region_id
        # The name of the region to which the VPC belongs.
        self.region_name = region_name
        # The ID of the VPC, which is the unique identifier of the VPC.
        self.vpc_id = vpc_id
        # The name of the VPC.
        self.vpc_name = vpc_name
        # The type of the VPC. Valid values:
        # 
        # - STANDARD: Standard VPC.
        # 
        # - EDS: EDS workspace VPC.
        self.vpc_type = vpc_type
        # The UID of the Alibaba Cloud account to which the VPC actually belongs.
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

        if self.region_name is not None:
            result['RegionName'] = self.region_name

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        if self.vpc_name is not None:
            result['VpcName'] = self.vpc_name

        if self.vpc_type is not None:
            result['VpcType'] = self.vpc_type

        if self.vpc_user_id is not None:
            result['VpcUserId'] = self.vpc_user_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('RegionName') is not None:
            self.region_name = m.get('RegionName')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        if m.get('VpcName') is not None:
            self.vpc_name = m.get('VpcName')

        if m.get('VpcType') is not None:
            self.vpc_type = m.get('VpcType')

        if m.get('VpcUserId') is not None:
            self.vpc_user_id = m.get('VpcUserId')

        return self

class DescribeResolverRulesResponseBodyRulesBindEdgeDnsClusters(DaraModel):
    def __init__(
        self,
        cluster_id: str = None,
        cluster_name: str = None,
        cluster_user_id: int = None,
    ):
        # The ID of the self-managed DNS cluster.
        self.cluster_id = cluster_id
        # The name of the self-managed DNS cluster.
        self.cluster_name = cluster_name
        # The user ID of the owner of the self-managed DNS cluster.
        self.cluster_user_id = cluster_user_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cluster_id is not None:
            result['ClusterId'] = self.cluster_id

        if self.cluster_name is not None:
            result['ClusterName'] = self.cluster_name

        if self.cluster_user_id is not None:
            result['ClusterUserId'] = self.cluster_user_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClusterId') is not None:
            self.cluster_id = m.get('ClusterId')

        if m.get('ClusterName') is not None:
            self.cluster_name = m.get('ClusterName')

        if m.get('ClusterUserId') is not None:
            self.cluster_user_id = m.get('ClusterUserId')

        return self

