# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class OnsGroupCreateRequest(DaraModel):
    def __init__(
        self,
        group_id: str = None,
        group_type: str = None,
        instance_id: str = None,
        remark: str = None,
    ):
        # The ID of the consumer group that you want to create. The value must meet the following requirements:
        # 
        # - The value must be 2 to 64 characters in length and can contain only letters, digits, hyphens (-), and underscores (_).
        # 
        # - If the instance for which you want to create the group has a namespace, the group ID must be unique within the instance. It cannot be the same as an existing group ID or topic name in the instance. Group IDs can be the same across different instances. For example, a group ID in Instance A can be the same as a group ID or a topic name in Instance B.
        # 
        # - If the instance for which you want to create the group does not have a namespace, the group ID must be globally unique across all instances and regions. It cannot be the same as any existing group ID or topic name.
        # 
        # > * The group ID cannot be changed after the group is created.
        # 
        # - To check whether an instance has a namespace, go to the **Basic Information** section on the **Instance Details** page in the ApsaraMQ for RocketMQ console.
        # 
        # This parameter is required.
        self.group_id = group_id
        # The protocol to which the group ID applies. Group IDs for the TCP and HTTP protocols cannot be used interchangeably. Create a separate group ID for each protocol. Valid values:
        # 
        # - **tcp**: This is the default value. The created group ID applies only to message sending and receiving over the TCP protocol.
        # 
        # - **http**: The created group ID applies only to message sending and receiving over the HTTP protocol.
        self.group_type = group_type
        # The ID of the instance to which the group belongs.
        self.instance_id = instance_id
        # The remarks on the group.
        self.remark = remark

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.group_id is not None:
            result['GroupId'] = self.group_id

        if self.group_type is not None:
            result['GroupType'] = self.group_type

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.remark is not None:
            result['Remark'] = self.remark

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GroupId') is not None:
            self.group_id = m.get('GroupId')

        if m.get('GroupType') is not None:
            self.group_type = m.get('GroupType')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('Remark') is not None:
            self.remark = m.get('Remark')

        return self

