# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class InstallUniBackupAgentRequest(DaraModel):
    def __init__(
        self,
        policy_id: int = None,
        resource_directory_account_id: int = None,
    ):
        # The ID of the database anti-ransomware backup policy.
        # > You can call the [DescribeUniBackupPolicies](~~DescribeUniBackupPolicies~~) operation to query the value of this parameter.
        # 
        # Before the call, use DescribeUniBackupPolicies to verify that AgentStatus is not INSTALLING. If it is INSTALLING, wait for the current installation to complete before calling this operation.
        # 
        # Before obtaining a valid PolicyId, you must first install the Security Center agent on the ECS instance, complete database discovery or manual registration, and then create a backup policy by calling CreateUniBackupPolicy.
        # 
        # This parameter is required.
        self.policy_id = policy_id
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to query the value of this parameter.
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.policy_id is not None:
            result['PolicyId'] = self.policy_id

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PolicyId') is not None:
            self.policy_id = m.get('PolicyId')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

