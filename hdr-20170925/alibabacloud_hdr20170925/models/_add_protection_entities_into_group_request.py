# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AddProtectionEntitiesIntoGroupRequest(DaraModel):
    def __init__(
        self,
        agent_port: int = None,
        deletion_protection: bool = None,
        group_id: str = None,
        instance_ids: str = None,
        storage_set_id: str = None,
        storage_set_partition_number: int = None,
    ):
        # The agent port.
        self.agent_port = agent_port
        # Specifies whether to enable deletion protection. Valid values:
        # - true: Enabled.
        # - false: Disabled.
        self.deletion_protection = deletion_protection
        # The ID of the protection group.
        # 
        # This parameter is required.
        self.group_id = group_id
        # The ECS instance IDs. Separate multiple IDs with commas. You can specify up to 10 IDs.
        self.instance_ids = instance_ids
        # The ID of the storage set. Specify the storage set to be used by drill cloud disks.
        self.storage_set_id = storage_set_id
        # The partition number of the storage set.
        self.storage_set_partition_number = storage_set_partition_number

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_port is not None:
            result['AgentPort'] = self.agent_port

        if self.deletion_protection is not None:
            result['DeletionProtection'] = self.deletion_protection

        if self.group_id is not None:
            result['GroupId'] = self.group_id

        if self.instance_ids is not None:
            result['InstanceIds'] = self.instance_ids

        if self.storage_set_id is not None:
            result['StorageSetId'] = self.storage_set_id

        if self.storage_set_partition_number is not None:
            result['StorageSetPartitionNumber'] = self.storage_set_partition_number

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AgentPort') is not None:
            self.agent_port = m.get('AgentPort')

        if m.get('DeletionProtection') is not None:
            self.deletion_protection = m.get('DeletionProtection')

        if m.get('GroupId') is not None:
            self.group_id = m.get('GroupId')

        if m.get('InstanceIds') is not None:
            self.instance_ids = m.get('InstanceIds')

        if m.get('StorageSetId') is not None:
            self.storage_set_id = m.get('StorageSetId')

        if m.get('StorageSetPartitionNumber') is not None:
            self.storage_set_partition_number = m.get('StorageSetPartitionNumber')

        return self

