# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_csas20230120 import models as main_models
from darabonba.model import DaraModel

class GetDeviceGroupResponseBody(DaraModel):
    def __init__(
        self,
        device_group: main_models.GetDeviceGroupResponseBodyDeviceGroup = None,
        request_id: str = None,
    ):
        # The device group details.
        self.device_group = device_group
        # Id of the request
        self.request_id = request_id

    def validate(self):
        if self.device_group:
            self.device_group.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.device_group is not None:
            result['DeviceGroup'] = self.device_group.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DeviceGroup') is not None:
            temp_model = main_models.GetDeviceGroupResponseBodyDeviceGroup()
            self.device_group = temp_model.from_map(m.get('DeviceGroup'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetDeviceGroupResponseBodyDeviceGroup(DaraModel):
    def __init__(
        self,
        description: str = None,
        device_group_id: str = None,
        dynamic_operator: str = None,
        dynamic_rule: main_models.Rule = None,
        group_type: str = None,
        is_default: str = None,
        match_dev_tags: List[str] = None,
        name: str = None,
    ):
        # The description of the device group.
        self.description = description
        # The ID of the device group.
        self.device_group_id = device_group_id
        # The operator for the dynamic device group rule.
        self.dynamic_operator = dynamic_operator
        # The matching rule for the dynamic device group.
        self.dynamic_rule = dynamic_rule
        # The type of the device group. Valid values:
        # - **static**: A static device group. Its members are terminal devices that are manually added.
        # - **dynamic**: A dynamic device group.
        self.group_type = group_type
        # Indicates whether the device group is a built-in system device group. Valid values:
        # - **true**: The device group is a built-in system device group.
        # - **false**: The device group is a custom device group.
        self.is_default = is_default
        # The IDs of the terminal devices associated with the device group.
        self.match_dev_tags = match_dev_tags
        # The name of the device group.
        self.name = name

    def validate(self):
        if self.dynamic_rule:
            self.dynamic_rule.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.device_group_id is not None:
            result['DeviceGroupId'] = self.device_group_id

        if self.dynamic_operator is not None:
            result['DynamicOperator'] = self.dynamic_operator

        if self.dynamic_rule is not None:
            result['DynamicRule'] = self.dynamic_rule.to_map()

        if self.group_type is not None:
            result['GroupType'] = self.group_type

        if self.is_default is not None:
            result['IsDefault'] = self.is_default

        if self.match_dev_tags is not None:
            result['MatchDevTags'] = self.match_dev_tags

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DeviceGroupId') is not None:
            self.device_group_id = m.get('DeviceGroupId')

        if m.get('DynamicOperator') is not None:
            self.dynamic_operator = m.get('DynamicOperator')

        if m.get('DynamicRule') is not None:
            temp_model = main_models.Rule()
            self.dynamic_rule = temp_model.from_map(m.get('DynamicRule'))

        if m.get('GroupType') is not None:
            self.group_type = m.get('GroupType')

        if m.get('IsDefault') is not None:
            self.is_default = m.get('IsDefault')

        if m.get('MatchDevTags') is not None:
            self.match_dev_tags = m.get('MatchDevTags')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

