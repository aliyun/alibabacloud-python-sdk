# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateCheckPolicyRequest(DaraModel):
    def __init__(
        self,
        dependent_policy_id: int = None,
        policy_id: int = None,
        policy_show_name: str = None,
        policy_type: str = None,
        resource_directory_account_id: int = None,
        type: str = None,
    ):
        # The ID of the associated parent policy.
        # 
        # (The dependency hierarchy from lowest to highest is section, requirement, and standard.)
        self.dependent_policy_id = dependent_policy_id
        # The ID of the custom policy.
        # >You can call the [ListCheckPolicies](~~ListCheckPolicies~~) operation to obtain this parameter.
        # 
        # This parameter is required.
        self.policy_id = policy_id
        # The name of the custom classification.
        self.policy_show_name = policy_show_name
        # The policy classification type of the custom check item rule. Valid values:
        # - **STANDARD**: Standard.
        # - **REQUIREMENT**: Requirement.
        # - **SECTION**: Section.
        # 
        # This parameter is required.
        self.policy_type = policy_type
        # The ID of the resource folder member accounts (Alibaba Cloud account).
        # >You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The name of the associated policy category. This parameter is required when PolicyType is set to STANDARD. Valid values:
        # - **AISPM**: AI configuration management (AISPM).
        # - **RISK**: Security risk.
        # - **COMPLIANCE**: Compliance risk.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dependent_policy_id is not None:
            result['DependentPolicyId'] = self.dependent_policy_id

        if self.policy_id is not None:
            result['PolicyId'] = self.policy_id

        if self.policy_show_name is not None:
            result['PolicyShowName'] = self.policy_show_name

        if self.policy_type is not None:
            result['PolicyType'] = self.policy_type

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DependentPolicyId') is not None:
            self.dependent_policy_id = m.get('DependentPolicyId')

        if m.get('PolicyId') is not None:
            self.policy_id = m.get('PolicyId')

        if m.get('PolicyShowName') is not None:
            self.policy_show_name = m.get('PolicyShowName')

        if m.get('PolicyType') is not None:
            self.policy_type = m.get('PolicyType')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

