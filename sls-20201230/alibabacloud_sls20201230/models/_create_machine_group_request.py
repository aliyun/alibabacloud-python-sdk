# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sls20201230 import models as main_models
from darabonba.model import DaraModel

class CreateMachineGroupRequest(DaraModel):
    def __init__(
        self,
        group_attribute: main_models.CreateMachineGroupRequestGroupAttribute = None,
        group_name: str = None,
        group_type: str = None,
        machine_identify_type: str = None,
        machine_list: List[str] = None,
    ):
        # The attributes of the machine group. For more information, see the groupAttribute parameter description in the following table.
        self.group_attribute = group_attribute
        # The name of the machine group. The naming rules are as follows:
        # 
        # - The name must be unique within the same project.
        # - The name can contain only lowercase letters, digits, hyphens (-), and underscores (_).
        # - The name must start and end with a lowercase letter or a digit.
        # - The name must be 3 to 128 characters in length.
        # 
        # This parameter is required.
        self.group_name = group_name
        # The type of the machine group. This parameter is optional and empty by default.
        self.group_type = group_type
        # The type of the machine identifier. Valid values:
        # 
        # - ip: IP-based machine group.
        # - userdefined: custom identifier-based machine group.
        # 
        # This parameter is required.
        self.machine_identify_type = machine_identify_type
        # The identifier information of the machine group.
        # 
        # - If machineIdentifyType is set to ip, enter the IP addresses of the servers.
        # - If machineIdentifyType is set to userdefined, enter the custom identifiers.
        # 
        # This parameter is required.
        self.machine_list = machine_list

    def validate(self):
        if self.group_attribute:
            self.group_attribute.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.group_attribute is not None:
            result['groupAttribute'] = self.group_attribute.to_map()

        if self.group_name is not None:
            result['groupName'] = self.group_name

        if self.group_type is not None:
            result['groupType'] = self.group_type

        if self.machine_identify_type is not None:
            result['machineIdentifyType'] = self.machine_identify_type

        if self.machine_list is not None:
            result['machineList'] = self.machine_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('groupAttribute') is not None:
            temp_model = main_models.CreateMachineGroupRequestGroupAttribute()
            self.group_attribute = temp_model.from_map(m.get('groupAttribute'))

        if m.get('groupName') is not None:
            self.group_name = m.get('groupName')

        if m.get('groupType') is not None:
            self.group_type = m.get('groupType')

        if m.get('machineIdentifyType') is not None:
            self.machine_identify_type = m.get('machineIdentifyType')

        if m.get('machineList') is not None:
            self.machine_list = m.get('machineList')

        return self

class CreateMachineGroupRequestGroupAttribute(DaraModel):
    def __init__(
        self,
        external_name: str = None,
        group_topic: str = None,
    ):
        # The identifier of the external management system on which the machine group depends.
        self.external_name = external_name
        # The topic of the machine group.
        self.group_topic = group_topic

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.external_name is not None:
            result['externalName'] = self.external_name

        if self.group_topic is not None:
            result['groupTopic'] = self.group_topic

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('externalName') is not None:
            self.external_name = m.get('externalName')

        if m.get('groupTopic') is not None:
            self.group_topic = m.get('groupTopic')

        return self

