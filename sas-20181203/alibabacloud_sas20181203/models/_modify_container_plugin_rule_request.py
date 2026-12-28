# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ModifyContainerPluginRuleRequest(DaraModel):
    def __init__(
        self,
        lang: str = None,
        mode: int = None,
        resource_directory_account_id: int = None,
        rule_id: int = None,
        rule_name: str = None,
        rule_type: int = None,
        selected_policy: List[str] = None,
        white_images: List[str] = None,
    ):
        # The language type of the request and response messages. Default value: **zh**. Valid values:
        # - **zh**: Chinese
        # - **en**: English
        self.lang = lang
        # The action mode of the rule. Valid values:
        # - **1**: Alert
        # - **2**: Block
        self.mode = mode
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to query the value of this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The rule ID.
        # > You can call the [ListSasContainerWebDefenseRule](https://help.aliyun.com/document_detail/2623606.html) operation to query the value of this parameter.
        # 
        # This parameter is required.
        self.rule_id = rule_id
        # The rule name.
        self.rule_name = rule_name
        # The rule type. Valid values:
        # - **0**: Custom
        # - **1**: Built-in
        self.rule_type = rule_type
        # The list of rule items.
        self.selected_policy = selected_policy
        # The list of whitelisted images.
        self.white_images = white_images

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.lang is not None:
            result['Lang'] = self.lang

        if self.mode is not None:
            result['Mode'] = self.mode

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.rule_id is not None:
            result['RuleId'] = self.rule_id

        if self.rule_name is not None:
            result['RuleName'] = self.rule_name

        if self.rule_type is not None:
            result['RuleType'] = self.rule_type

        if self.selected_policy is not None:
            result['SelectedPolicy'] = self.selected_policy

        if self.white_images is not None:
            result['WhiteImages'] = self.white_images

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('RuleId') is not None:
            self.rule_id = m.get('RuleId')

        if m.get('RuleName') is not None:
            self.rule_name = m.get('RuleName')

        if m.get('RuleType') is not None:
            self.rule_type = m.get('RuleType')

        if m.get('SelectedPolicy') is not None:
            self.selected_policy = m.get('SelectedPolicy')

        if m.get('WhiteImages') is not None:
            self.white_images = m.get('WhiteImages')

        return self

