# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyBackupPolicyStatusRequest(DaraModel):
    def __init__(
        self,
        id: int = None,
        policy_version: str = None,
        resource_directory_account_id: int = None,
        status: str = None,
    ):
        # The ID of the protection policy to start or shutdown.
        # 
        # This parameter is required.
        self.id = id
        # The version of the policy to enable or disable. Set the value to **2.0.0**, which indicates that the version of the policy to enable or disable is 2.0.0.
        self.policy_version = policy_version
        self.resource_directory_account_id = resource_directory_account_id
        # Specifies whether to enable or disable the protection policy. Valid values:
        # 
        # - **enabled**: enables the protection policy. After the policy is enabled, the anti-ransomware feature protects your server data by backing up data on specified servers based on the protection policy.
        # - **disabled**: disables the protection policy. After the policy is disabled, running backup nodes are stopped.
        # 
        # > Backup nodes consume network bandwidth when you execute them. We recommend that you enable the policy and execute data backup nodes during off-peak hours.
        # 
        # This parameter is required.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['Id'] = self.id

        if self.policy_version is not None:
            result['PolicyVersion'] = self.policy_version

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('PolicyVersion') is not None:
            self.policy_version = m.get('PolicyVersion')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

