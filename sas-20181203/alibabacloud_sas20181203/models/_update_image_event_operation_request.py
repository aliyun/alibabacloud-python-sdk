# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateImageEventOperationRequest(DaraModel):
    def __init__(
        self,
        conditions: str = None,
        id: int = None,
        note: str = None,
        resource_directory_account_id: int = None,
        scenarios: str = None,
        source: str = None,
    ):
        # The conditions of the rule. The value is in JSON format. Valid keys:
        # - **condition**: the match condition.
        # - **type**: the match type.
        # - **value**: the match value.
        self.conditions = conditions
        # The ID of the alert handling rule.
        # > You can call the [DescribeImageEventOperationPage](~~DescribeImageEventOperationPage~~) operation to query this parameter.
        self.id = id
        # The note to be added.
        self.note = note
        # The ID of the member accounts in the resource folder, which is an Alibaba Cloud account ID.
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to query this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The scope of the rule. The value is in JSON format. Valid keys:
        # - **type**: the scope type.
        # - **value**: the scope value.
        # > This parameter and the Source parameter cannot be left empty at the same time. If the Source parameter is set to agentless, this parameter does not take effect.
        self.scenarios = scenarios
        # The source of the whitelist. Valid values:
        # - **image**: image.
        # - **agentless**: agentless detection.
        # > This parameter and the Scenarios parameter cannot be left empty at the same time. If this parameter is set to agentless, the Scenarios parameter does not take effect.
        self.source = source

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.conditions is not None:
            result['Conditions'] = self.conditions

        if self.id is not None:
            result['Id'] = self.id

        if self.note is not None:
            result['Note'] = self.note

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.scenarios is not None:
            result['Scenarios'] = self.scenarios

        if self.source is not None:
            result['Source'] = self.source

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Conditions') is not None:
            self.conditions = m.get('Conditions')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Note') is not None:
            self.note = m.get('Note')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Scenarios') is not None:
            self.scenarios = m.get('Scenarios')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        return self

