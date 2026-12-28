# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cloudfw20171207 import models as main_models
from darabonba.model import DaraModel

class AddAddressBookShrinkRequest(DaraModel):
    def __init__(
        self,
        ack_cluster_connector_id: str = None,
        ack_labels: List[main_models.AddAddressBookShrinkRequestAckLabels] = None,
        ack_namespaces: List[str] = None,
        address_list: str = None,
        asset_member_uids_shrink: str = None,
        asset_region_resource_types_shrink: str = None,
        auto_add_tag_ecs: str = None,
        description: str = None,
        group_name: str = None,
        group_type: str = None,
        lang: str = None,
        source_ip: str = None,
        tag_list: List[main_models.AddAddressBookShrinkRequestTagList] = None,
        tag_relation: str = None,
    ):
        # The ID of the ACK cluster connector. You can obtain the value from the following API operation:
        # - [DescribeAckClusterConnectors](~~DescribeAckClusterConnectors~~): Lists ACK cluster connectors.
        self.ack_cluster_connector_id = ack_cluster_connector_id
        # The list of ACK cluster pod labels.
        # 
        # > A maximum of 10 labels can be specified.
        self.ack_labels = ack_labels
        # The list of ACK cluster pod namespaces.
        # > A maximum of 10 namespaces can be specified.
        self.ack_namespaces = ack_namespaces
        # The list of addresses in the address book. Separate multiple addresses with commas (,). In each address element, separate the address and the description with a space.
        # 
        # > This parameter is required when GroupType is set to `ip`, `port`, or `domain`.
        # 
        # - When GroupType is set to `ip`, enter IP addresses in the address list. Example: 192.0.XX.XX/32 Development CIDR block, 10.0.0.X/24, 192.0.XX.XX/24 Test CIDR block.
        # 
        # - When GroupType is set to `port`, enter ports or port ranges in the address list. Example: 80 HTTP port, 100/200, 3306 Database port.
        # 
        #   A single port is equivalent to a port range with the same start and end ports. For example, `80` and `80/80` represent the same port. Duplicate or equivalent formats in the same request are deduplicated, and only one is retained. Ports are stored in the `Start port/End port` format. When you query a single port, a range with the same start and end ports is returned. For example, if you enter `80`, DescribeAddressBook returns `80/80`.
        # 
        # - When GroupType is set to `domain`, enter domain names in the address list. Example: example.com Test domain name, aliyundoc.com, www.aliyun.com Alibaba Cloud official website.
        self.address_list = address_list
        # The list of member accounts for the asset address book.
        self.asset_member_uids_shrink = asset_member_uids_shrink
        # The asset address book, region, and resource type list.
        self.asset_region_resource_types_shrink = asset_region_resource_types_shrink
        # Specifies whether it is set to automatically add the public IP addresses of Elastic Compute Service (ECS) instances that match a new label to the address book.
        self.auto_add_tag_ecs = auto_add_tag_ecs
        # The description of the address book.
        # 
        # This parameter is required.
        self.description = description
        # The name of the address book.
        # 
        # This parameter is required.
        self.group_name = group_name
        # The type of the address book.
        # 
        # This parameter is required.
        self.group_type = group_type
        # The language of the address book description.
        self.lang = lang
        # The source IP address of the requester.
        self.source_ip = source_ip
        # The list of ECS tags.
        self.tag_list = tag_list
        # The relationship among multiple ECS tags to be matched.
        self.tag_relation = tag_relation

    def validate(self):
        if self.ack_labels:
            for v1 in self.ack_labels:
                 if v1:
                    v1.validate()
        if self.tag_list:
            for v1 in self.tag_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ack_cluster_connector_id is not None:
            result['AckClusterConnectorId'] = self.ack_cluster_connector_id

        result['AckLabels'] = []
        if self.ack_labels is not None:
            for k1 in self.ack_labels:
                result['AckLabels'].append(k1.to_map() if k1 else None)

        if self.ack_namespaces is not None:
            result['AckNamespaces'] = self.ack_namespaces

        if self.address_list is not None:
            result['AddressList'] = self.address_list

        if self.asset_member_uids_shrink is not None:
            result['AssetMemberUids'] = self.asset_member_uids_shrink

        if self.asset_region_resource_types_shrink is not None:
            result['AssetRegionResourceTypes'] = self.asset_region_resource_types_shrink

        if self.auto_add_tag_ecs is not None:
            result['AutoAddTagEcs'] = self.auto_add_tag_ecs

        if self.description is not None:
            result['Description'] = self.description

        if self.group_name is not None:
            result['GroupName'] = self.group_name

        if self.group_type is not None:
            result['GroupType'] = self.group_type

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.source_ip is not None:
            result['SourceIp'] = self.source_ip

        result['TagList'] = []
        if self.tag_list is not None:
            for k1 in self.tag_list:
                result['TagList'].append(k1.to_map() if k1 else None)

        if self.tag_relation is not None:
            result['TagRelation'] = self.tag_relation

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AckClusterConnectorId') is not None:
            self.ack_cluster_connector_id = m.get('AckClusterConnectorId')

        self.ack_labels = []
        if m.get('AckLabels') is not None:
            for k1 in m.get('AckLabels'):
                temp_model = main_models.AddAddressBookShrinkRequestAckLabels()
                self.ack_labels.append(temp_model.from_map(k1))

        if m.get('AckNamespaces') is not None:
            self.ack_namespaces = m.get('AckNamespaces')

        if m.get('AddressList') is not None:
            self.address_list = m.get('AddressList')

        if m.get('AssetMemberUids') is not None:
            self.asset_member_uids_shrink = m.get('AssetMemberUids')

        if m.get('AssetRegionResourceTypes') is not None:
            self.asset_region_resource_types_shrink = m.get('AssetRegionResourceTypes')

        if m.get('AutoAddTagEcs') is not None:
            self.auto_add_tag_ecs = m.get('AutoAddTagEcs')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('GroupName') is not None:
            self.group_name = m.get('GroupName')

        if m.get('GroupType') is not None:
            self.group_type = m.get('GroupType')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('SourceIp') is not None:
            self.source_ip = m.get('SourceIp')

        self.tag_list = []
        if m.get('TagList') is not None:
            for k1 in m.get('TagList'):
                temp_model = main_models.AddAddressBookShrinkRequestTagList()
                self.tag_list.append(temp_model.from_map(k1))

        if m.get('TagRelation') is not None:
            self.tag_relation = m.get('TagRelation')

        return self

class AddAddressBookShrinkRequestTagList(DaraModel):
    def __init__(
        self,
        tag_key: str = None,
        tag_value: str = None,
    ):
        # The key of the ECS tag.
        self.tag_key = tag_key
        # The value of the ECS tag.
        self.tag_value = tag_value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tag_key is not None:
            result['TagKey'] = self.tag_key

        if self.tag_value is not None:
            result['TagValue'] = self.tag_value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TagKey') is not None:
            self.tag_key = m.get('TagKey')

        if m.get('TagValue') is not None:
            self.tag_value = m.get('TagValue')

        return self

class AddAddressBookShrinkRequestAckLabels(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The key of the ACK cluster pod label.
        self.key = key
        # The value of the ACK cluster pod label.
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

