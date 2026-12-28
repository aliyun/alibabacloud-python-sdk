# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class UpdateFileProtectClientRuleStatusRequest(DaraModel):
    def __init__(
        self,
        alert_level: int = None,
        exclude_id_list: List[int] = None,
        file_name: str = None,
        id_list: List[int] = None,
        platform: str = None,
        resource_directory_account_id: int = None,
        rule_action: str = None,
        rule_name: str = None,
        select_all: bool = None,
        status: int = None,
    ):
        # The alert notification level. Valid values:
        # 
        # - 0: No alert.
        # 
        # - 1: Reminder.
        # 
        # - 2: Suspicious.
        # 
        # - 3: High-risk.
        self.alert_level = alert_level
        # The list of excluded rule IDs.
        self.exclude_id_list = exclude_id_list
        # The file name.
        self.file_name = file_name
        # The list of rule IDs.
        self.id_list = id_list
        # The operating system type. Valid values:
        # 
        # - **windows**: Windows.
        # - **linux**: Linux.
        self.platform = platform
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The action of the rule. Valid values:
        # 
        # - **block**: Block.
        # 
        # - **monitor**: Monitor.
        # 
        # - **pass**: Allow.
        self.rule_action = rule_action
        # The name of the rule.
        self.rule_name = rule_name
        # Specifies whether to select all.
        # 
        # This parameter is required.
        self.select_all = select_all
        # The policy status. Valid values:
        # - **0**: Disabled.
        # - **1**: Enabled.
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
        if self.alert_level is not None:
            result['AlertLevel'] = self.alert_level

        if self.exclude_id_list is not None:
            result['ExcludeIdList'] = self.exclude_id_list

        if self.file_name is not None:
            result['FileName'] = self.file_name

        if self.id_list is not None:
            result['IdList'] = self.id_list

        if self.platform is not None:
            result['Platform'] = self.platform

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.rule_action is not None:
            result['RuleAction'] = self.rule_action

        if self.rule_name is not None:
            result['RuleName'] = self.rule_name

        if self.select_all is not None:
            result['SelectAll'] = self.select_all

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AlertLevel') is not None:
            self.alert_level = m.get('AlertLevel')

        if m.get('ExcludeIdList') is not None:
            self.exclude_id_list = m.get('ExcludeIdList')

        if m.get('FileName') is not None:
            self.file_name = m.get('FileName')

        if m.get('IdList') is not None:
            self.id_list = m.get('IdList')

        if m.get('Platform') is not None:
            self.platform = m.get('Platform')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('RuleAction') is not None:
            self.rule_action = m.get('RuleAction')

        if m.get('RuleName') is not None:
            self.rule_name = m.get('RuleName')

        if m.get('SelectAll') is not None:
            self.select_all = m.get('SelectAll')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

