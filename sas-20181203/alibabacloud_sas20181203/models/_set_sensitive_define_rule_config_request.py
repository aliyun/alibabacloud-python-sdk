# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SetSensitiveDefineRuleConfigRequest(DaraModel):
    def __init__(
        self,
        config: str = None,
        enable_new_rule: int = None,
        resource_directory_account_id: int = None,
        source: str = None,
    ):
        # The custom rule configuration. The key can be set to the following values:
        # - **classKey**: the keyword of the check item category.
        # - **ruleList**: the keyword of the rule.
        self.config = config
        # Specifies whether to enable automatic checks for new rules. This parameter takes effect only for agentless checks. Valid values:
        # 
        # - **0**: disabled.
        # 
        # - **1**: enabled.
        self.enable_new_rule = enable_new_rule
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The source of the sensitive file check item. Valid values:
        # - **image**: image.
        # - **agentless**: agentless.
        self.source = source

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.config is not None:
            result['Config'] = self.config

        if self.enable_new_rule is not None:
            result['EnableNewRule'] = self.enable_new_rule

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.source is not None:
            result['Source'] = self.source

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Config') is not None:
            self.config = m.get('Config')

        if m.get('EnableNewRule') is not None:
            self.enable_new_rule = m.get('EnableNewRule')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        return self

