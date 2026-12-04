# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class DeleteCheckPolicyRequest(DaraModel):
    def __init__(
        self,
        policy_ids: List[int] = None,
        policy_type: str = None,
        resource_directory_account_id: int = None,
    ):
        # The array of policies to delete.
        # 
        # This parameter is required.
        self.policy_ids = policy_ids
        # The policy type of the custom check item rule. Valid values:
        # - **STANDARD**: standard policy
        # - **REQUIREMENT**: requirement policy
        # - **SECTION**: section policy
        # 
        # This parameter is required.
        self.policy_type = policy_type
        # The ID of the resource folder member accounts (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.policy_ids is not None:
            result['PolicyIds'] = self.policy_ids

        if self.policy_type is not None:
            result['PolicyType'] = self.policy_type

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PolicyIds') is not None:
            self.policy_ids = m.get('PolicyIds')

        if m.get('PolicyType') is not None:
            self.policy_type = m.get('PolicyType')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

