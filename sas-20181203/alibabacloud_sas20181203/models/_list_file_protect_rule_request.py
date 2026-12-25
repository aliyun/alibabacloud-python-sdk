# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListFileProtectRuleRequest(DaraModel):
    def __init__(
        self,
        alert_level: int = None,
        current_page: int = None,
        page_size: int = None,
        platform: str = None,
        resource_directory_account_id: int = None,
        rule_action: str = None,
        rule_name: str = None,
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
        # The page number of the current page in a paging query.
        self.current_page = current_page
        # Specifies the maximum number of entries to return per page in a paging query.
        self.page_size = page_size
        # The operating system type. Valid values:
        # 
        # - **windows**: Windows
        # - **linux**: Linux
        self.platform = platform
        self.resource_directory_account_id = resource_directory_account_id
        # The action that the rule takes on the client. Valid values:
        # 
        # - pass: Allow.
        # 
        # - alert: Alert.
        self.rule_action = rule_action
        # The name of the rule.
        self.rule_name = rule_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alert_level is not None:
            result['AlertLevel'] = self.alert_level

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.platform is not None:
            result['Platform'] = self.platform

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.rule_action is not None:
            result['RuleAction'] = self.rule_action

        if self.rule_name is not None:
            result['RuleName'] = self.rule_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AlertLevel') is not None:
            self.alert_level = m.get('AlertLevel')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Platform') is not None:
            self.platform = m.get('Platform')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('RuleAction') is not None:
            self.rule_action = m.get('RuleAction')

        if m.get('RuleName') is not None:
            self.rule_name = m.get('RuleName')

        return self

