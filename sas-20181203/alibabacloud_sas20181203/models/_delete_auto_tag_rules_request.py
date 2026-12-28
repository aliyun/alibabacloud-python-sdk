# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteAutoTagRulesRequest(DaraModel):
    def __init__(
        self,
        resource_directory_account_id: int = None,
        rule_id_list: str = None,
    ):
        # The ID of the member accounts (Alibaba Cloud accounts) in the resource folder.
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain the parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The IDs of the rules. Separate multiple IDs with commas.
        # > You can call the [ListAutoTagRules](~~ListAutoTagRules~~) operation to query the IDs.
        # 
        # This parameter is required.
        self.rule_id_list = rule_id_list

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.rule_id_list is not None:
            result['RuleIdList'] = self.rule_id_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('RuleIdList') is not None:
            self.rule_id_list = m.get('RuleIdList')

        return self

