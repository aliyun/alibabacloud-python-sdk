# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ExecBackupClientTaskRequest(DaraModel):
    def __init__(
        self,
        exec_type: str = None,
        policy_id: int = None,
        uuid_list: List[str] = None,
    ):
        # The execution type. Valid values:
        # - **ExecuteBackupPlan**: Executes a backup.
        # 
        # This parameter is required.
        self.exec_type = exec_type
        # The ID of the policy for which you want to execute the task.
        # > Call the [DescribeBackupPolicies](~~DescribeBackupPolicies~~) operation to obtain this parameter.
        self.policy_id = policy_id
        # The list of UUIDs of the servers on which you want to execute the task.
        # > Call the [DescribeCloudCenterInstances](~~DescribeCloudCenterInstances~~) operation to obtain this parameter.
        self.uuid_list = uuid_list

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.exec_type is not None:
            result['ExecType'] = self.exec_type

        if self.policy_id is not None:
            result['PolicyId'] = self.policy_id

        if self.uuid_list is not None:
            result['UuidList'] = self.uuid_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ExecType') is not None:
            self.exec_type = m.get('ExecType')

        if m.get('PolicyId') is not None:
            self.policy_id = m.get('PolicyId')

        if m.get('UuidList') is not None:
            self.uuid_list = m.get('UuidList')

        return self

