# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_nis20211216 import models as main_models
from darabonba.model import DaraModel

class CreateNetworkPathRequest(DaraModel):
    def __init__(
        self,
        network_path_description: str = None,
        network_path_name: str = None,
        protocol: str = None,
        region_id: str = None,
        resource_group_id: str = None,
        source_ali_uid: int = None,
        source_id: str = None,
        source_ip_address: str = None,
        source_port: int = None,
        source_type: str = None,
        tag: List[main_models.CreateNetworkPathRequestTag] = None,
        target_ali_uid: int = None,
        target_id: str = None,
        target_ip_address: str = None,
        target_port: int = None,
        target_type: str = None,
        use_multi_account: bool = None,
    ):
        # The description of the network path.
        self.network_path_description = network_path_description
        # The name of the path.
        # 
        # This parameter is required.
        self.network_path_name = network_path_name
        # The protocol type. Valid values:
        # - **tcp**: Transmission Control Protocol (TCP).
        # - **udp**: User Datagram Protocol (UDP).
        # - **icmp**: Internet Control Message Protocol (ICMP).
        # 
        # > You must specify the Protocol parameter when you call this operation.
        self.protocol = protocol
        # The ID of the region where the network analysis path is created.
        self.region_id = region_id
        # The resource group to which the path belongs.
        self.resource_group_id = resource_group_id
        # The UID of the Alibaba Cloud account to which the source resource belongs. This parameter takes effect only when the multi-account mode is enabled. If you do not specify this parameter, the UID of the caller\"s Alibaba Cloud account is used.
        self.source_ali_uid = source_ali_uid
        # The ID of the source resource.
        # 
        # This parameter is required.
        self.source_id = source_id
        # The source IP address.
        self.source_ip_address = source_ip_address
        # The source port.
        self.source_port = source_port
        # The type of the source resource. Valid values:
        # - **ecs**: Elastic Compute Service (ECS) instance.
        # - **internetIp**: public IP address.
        # - **vsw**: vSwitch.
        # - **vpn**: VPN gateway.
        # - **vbr**: Virtual Border Router (VBR).
        # 
        # This parameter is required.
        self.source_type = source_type
        # The list of tags.
        self.tag = tag
        # The UID of the Alibaba Cloud account to which the destination resource belongs. This parameter takes effect only when the multi-account mode is enabled. If you do not specify this parameter, the UID of the caller\"s Alibaba Cloud account is used.
        self.target_ali_uid = target_ali_uid
        # The ID of the destination resource.
        # > You must specify the TargetId parameter when you call this operation.
        self.target_id = target_id
        # The destination IP address.
        self.target_ip_address = target_ip_address
        # The destination port.
        self.target_port = target_port
        # The type of the destination resource. Valid values:
        # - **ecs**: Elastic Compute Service (ECS) instance. 
        # - **internetIp**: public IP address.
        # - **vsw**: vSwitch.
        # - **vpn**: VPN gateway.
        # - **vbr**: Virtual Border Router (VBR).
        # - **clb**: Classic Load Balancer (CLB) instance.
        # 
        # > You must specify the TargetType parameter when you call this operation.
        self.target_type = target_type
        # Specifies whether to use the multi-account mode. If you set this parameter to true, the management account of the resource directory or the delegated administrator of Network Intelligence Service (NIS) can specify the source and destination accounts within its management scope. Default value: false.
        self.use_multi_account = use_multi_account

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
        if self.network_path_description is not None:
            result['NetworkPathDescription'] = self.network_path_description

        if self.network_path_name is not None:
            result['NetworkPathName'] = self.network_path_name

        if self.protocol is not None:
            result['Protocol'] = self.protocol

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.source_ali_uid is not None:
            result['SourceAliUid'] = self.source_ali_uid

        if self.source_id is not None:
            result['SourceId'] = self.source_id

        if self.source_ip_address is not None:
            result['SourceIpAddress'] = self.source_ip_address

        if self.source_port is not None:
            result['SourcePort'] = self.source_port

        if self.source_type is not None:
            result['SourceType'] = self.source_type

        result['Tag'] = []
        if self.tag is not None:
            for k1 in self.tag:
                result['Tag'].append(k1.to_map() if k1 else None)

        if self.target_ali_uid is not None:
            result['TargetAliUid'] = self.target_ali_uid

        if self.target_id is not None:
            result['TargetId'] = self.target_id

        if self.target_ip_address is not None:
            result['TargetIpAddress'] = self.target_ip_address

        if self.target_port is not None:
            result['TargetPort'] = self.target_port

        if self.target_type is not None:
            result['TargetType'] = self.target_type

        if self.use_multi_account is not None:
            result['UseMultiAccount'] = self.use_multi_account

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('NetworkPathDescription') is not None:
            self.network_path_description = m.get('NetworkPathDescription')

        if m.get('NetworkPathName') is not None:
            self.network_path_name = m.get('NetworkPathName')

        if m.get('Protocol') is not None:
            self.protocol = m.get('Protocol')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('SourceAliUid') is not None:
            self.source_ali_uid = m.get('SourceAliUid')

        if m.get('SourceId') is not None:
            self.source_id = m.get('SourceId')

        if m.get('SourceIpAddress') is not None:
            self.source_ip_address = m.get('SourceIpAddress')

        if m.get('SourcePort') is not None:
            self.source_port = m.get('SourcePort')

        if m.get('SourceType') is not None:
            self.source_type = m.get('SourceType')

        self.tag = []
        if m.get('Tag') is not None:
            for k1 in m.get('Tag'):
                temp_model = main_models.CreateNetworkPathRequestTag()
                self.tag.append(temp_model.from_map(k1))

        if m.get('TargetAliUid') is not None:
            self.target_ali_uid = m.get('TargetAliUid')

        if m.get('TargetId') is not None:
            self.target_id = m.get('TargetId')

        if m.get('TargetIpAddress') is not None:
            self.target_ip_address = m.get('TargetIpAddress')

        if m.get('TargetPort') is not None:
            self.target_port = m.get('TargetPort')

        if m.get('TargetType') is not None:
            self.target_type = m.get('TargetType')

        if m.get('UseMultiAccount') is not None:
            self.use_multi_account = m.get('UseMultiAccount')

        return self



class CreateNetworkPathRequestTag(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The tag key. The key can be up to 128 characters in length, and cannot start with `aliyun` or `acs:`. It cannot contain `http://` or `https://`.
        # 
        # You can add up to 20 tags in a single call.
        self.key = key
        # The tag value. You can specify up to 20 tag values. The value can be an empty string.
        # 
        # The value can be up to 128 characters in length, and cannot start with `aliyun` or `acs:`. It cannot contain `http://` or `https://`.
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

