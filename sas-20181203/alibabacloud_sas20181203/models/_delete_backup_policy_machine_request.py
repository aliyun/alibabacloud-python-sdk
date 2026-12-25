# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class DeleteBackupPolicyMachineRequest(DaraModel):
    def __init__(
        self,
        policy_id: int = None,
        policy_version: str = None,
        resource_directory_account_id: int = None,
        uuid: str = None,
        uuid_list: List[str] = None,
    ):
        # The ID of the anti-ransomware backup policy.
        # > You can call the [DescribeBackupPolicies](~~DescribeBackupPolicies~~) operation to obtain the value of this parameter.
        # 
        # This parameter is required.
        self.policy_id = policy_id
        # The version of the policy. Valid values:
        # - **1.0.0**
        # - **2.0.0**
        # > You can call the [DescribeBackupPolicies](~~DescribeBackupPolicies~~) operation to obtain the value of this parameter.
        # 
        # This parameter is required.
        self.policy_version = policy_version
        # The ID of the resource folder member accounts (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain the value of this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The UUID of the server protected by the anti-ransomware backup policy.
        # 
        # > `UuidList` and `UUID` cannot both be empty.
        self.uuid = uuid
        # The UUIDs of the servers protected by the anti-ransomware backup policy.
        # 
        # > `UuidList` and `UUID` cannot both be empty.
        self.uuid_list = uuid_list

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.policy_id is not None:
            result['PolicyId'] = self.policy_id

        if self.policy_version is not None:
            result['PolicyVersion'] = self.policy_version

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.uuid is not None:
            result['Uuid'] = self.uuid

        if self.uuid_list is not None:
            result['UuidList'] = self.uuid_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PolicyId') is not None:
            self.policy_id = m.get('PolicyId')

        if m.get('PolicyVersion') is not None:
            self.policy_version = m.get('PolicyVersion')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Uuid') is not None:
            self.uuid = m.get('Uuid')

        if m.get('UuidList') is not None:
            self.uuid_list = m.get('UuidList')

        return self

