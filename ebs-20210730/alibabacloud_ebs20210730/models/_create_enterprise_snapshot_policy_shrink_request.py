# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ebs20210730 import models as main_models
from darabonba.model import DaraModel

class CreateEnterpriseSnapshotPolicyShrinkRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        cross_region_copy_info_shrink: str = None,
        desc: str = None,
        name: str = None,
        region_id: str = None,
        resource_group_id: str = None,
        retain_rule_shrink: str = None,
        schedule_shrink: str = None,
        special_retain_rules_shrink: str = None,
        state: str = None,
        storage_rule_shrink: str = None,
        tag: List[main_models.CreateEnterpriseSnapshotPolicyShrinkRequestTag] = None,
        target_type: str = None,
    ):
        # The client token that is used to ensure the idempotence of the request. You can use the client to generate the value, but you must ensure that it is unique among different requests. The token can contain only ASCII characters and cannot exceed 64 characters in length. For more information, see [How to ensure idempotence](https://help.aliyun.com/document_detail/25693.html).
        self.client_token = client_token
        # The snapshot replication information.
        self.cross_region_copy_info_shrink = cross_region_copy_info_shrink
        # The description.
        self.desc = desc
        # The policy name.
        # 
        # This parameter is required.
        self.name = name
        # The region ID. You can call the DescribeRegions operation to query the regions that support asynchronous replication.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The ID of the resource group.
        self.resource_group_id = resource_group_id
        # The retention rule.
        # 
        # This parameter is required.
        self.retain_rule_shrink = retain_rule_shrink
        # The schedule rule.
        # 
        # This parameter is required.
        self.schedule_shrink = schedule_shrink
        # The special retention rules.
        self.special_retain_rules_shrink = special_retain_rules_shrink
        # The state. Valid values:
        # 
        # - DISABLED
        # - ENABLED
        self.state = state
        # The advanced snapshot feature.
        self.storage_rule_shrink = storage_rule_shrink
        # The tag key-value pairs. Valid values of N: 1 to 20.
        self.tag = tag
        # The type. Valid values:
        # 
        # - DISK
        # 
        # This parameter is required.
        self.target_type = target_type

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
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.cross_region_copy_info_shrink is not None:
            result['CrossRegionCopyInfo'] = self.cross_region_copy_info_shrink

        if self.desc is not None:
            result['Desc'] = self.desc

        if self.name is not None:
            result['Name'] = self.name

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.retain_rule_shrink is not None:
            result['RetainRule'] = self.retain_rule_shrink

        if self.schedule_shrink is not None:
            result['Schedule'] = self.schedule_shrink

        if self.special_retain_rules_shrink is not None:
            result['SpecialRetainRules'] = self.special_retain_rules_shrink

        if self.state is not None:
            result['State'] = self.state

        if self.storage_rule_shrink is not None:
            result['StorageRule'] = self.storage_rule_shrink

        result['Tag'] = []
        if self.tag is not None:
            for k1 in self.tag:
                result['Tag'].append(k1.to_map() if k1 else None)

        if self.target_type is not None:
            result['TargetType'] = self.target_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('CrossRegionCopyInfo') is not None:
            self.cross_region_copy_info_shrink = m.get('CrossRegionCopyInfo')

        if m.get('Desc') is not None:
            self.desc = m.get('Desc')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('RetainRule') is not None:
            self.retain_rule_shrink = m.get('RetainRule')

        if m.get('Schedule') is not None:
            self.schedule_shrink = m.get('Schedule')

        if m.get('SpecialRetainRules') is not None:
            self.special_retain_rules_shrink = m.get('SpecialRetainRules')

        if m.get('State') is not None:
            self.state = m.get('State')

        if m.get('StorageRule') is not None:
            self.storage_rule_shrink = m.get('StorageRule')

        self.tag = []
        if m.get('Tag') is not None:
            for k1 in m.get('Tag'):
                temp_model = main_models.CreateEnterpriseSnapshotPolicyShrinkRequestTag()
                self.tag.append(temp_model.from_map(k1))

        if m.get('TargetType') is not None:
            self.target_type = m.get('TargetType')

        return self

class CreateEnterpriseSnapshotPolicyShrinkRequestTag(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The tag key of the resource.
        # 
        # This parameter is required.
        self.key = key
        # The tag value of the resource.
        # 
        # This parameter is required.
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

