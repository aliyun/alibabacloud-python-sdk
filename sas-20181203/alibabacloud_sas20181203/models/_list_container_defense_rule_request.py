# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class ListContainerDefenseRuleRequest(DaraModel):
    def __init__(
        self,
        conditions: List[main_models.ListContainerDefenseRuleRequestConditions] = None,
        current_page: int = None,
        is_default_rule: int = None,
        lang: str = None,
        page_size: int = None,
        resource_directory_account_id: int = None,
        rule_type: int = None,
    ):
        # The list of conditions.
        self.conditions = conditions
        # Specifies the page number of the returned results. Default value: **1**.
        self.current_page = current_page
        # Specifies whether the rule is a default system rule. <notice>**[Deprecated]**</notice>
        self.is_default_rule = is_default_rule
        # The language of the request and response. Default value: **zh**. Valid values:
        # - **zh**: Chinese.
        # - **en**: English.
        self.lang = lang
        # Specifies the maximum number of entries to return on each page during a paged query. The default number of entries per page is 20. If the PageSize parameter is left empty, 20 entries are returned by default for paging.
        # > Specify a value for PageSize.
        self.page_size = page_size
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # > Invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to retrieve this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The rule type. Valid values:
        # - 1: System rule.
        # - 2: User rule.
        self.rule_type = rule_type

    def validate(self):
        if self.conditions:
            for v1 in self.conditions:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Conditions'] = []
        if self.conditions is not None:
            for k1 in self.conditions:
                result['Conditions'].append(k1.to_map() if k1 else None)

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.is_default_rule is not None:
            result['IsDefaultRule'] = self.is_default_rule

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.rule_type is not None:
            result['RuleType'] = self.rule_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.conditions = []
        if m.get('Conditions') is not None:
            for k1 in m.get('Conditions'):
                temp_model = main_models.ListContainerDefenseRuleRequestConditions()
                self.conditions.append(temp_model.from_map(k1))

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('IsDefaultRule') is not None:
            self.is_default_rule = m.get('IsDefaultRule')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('RuleType') is not None:
            self.rule_type = m.get('RuleType')

        return self

class ListContainerDefenseRuleRequestConditions(DaraModel):
    def __init__(
        self,
        type: str = None,
        value: str = None,
    ):
        # The condition type. Valid values:
        # 
        # - **ruleName**: The rule name.
        self.type = type
        # The condition value.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.type is not None:
            result['Type'] = self.type

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

