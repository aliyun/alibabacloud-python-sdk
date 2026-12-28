# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateMaliciousFileWhitelistConfigRequest(DaraModel):
    def __init__(
        self,
        config_id: int = None,
        event_name: str = None,
        field: str = None,
        field_value: str = None,
        operator: str = None,
        remark: str = None,
        resource_directory_account_id: int = None,
        source: str = None,
        target_type: str = None,
        target_value: str = None,
    ):
        # The rule ID. This parameter is optional. If you do not specify this parameter, a new whitelist rule is created.
        self.config_id = config_id
        # The alerting name. Valid values:
        # - ALL: all Alarm Metric
        self.event_name = event_name
        # The field to be whitelisted.
        self.field = field
        # The value of the field to be whitelisted.
        self.field_value = field_value
        # The operator used for rule evaluation. Valid values:
        # - strEqual: string equality
        self.operator = operator
        # The remark.
        self.remark = remark
        # The ID of the member accounts in the resource folder. The member accounts are Alibaba Cloud accounts.
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain the value of this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The business source. Valid values:
        # - agentless: agentless detection
        self.source = source
        # The type of the target to which the rule applies. Valid values:
        # - ALL: all assets
        # - SELECTION_KEY: assets selected by using the asset selection component
        self.target_type = target_type
        # The scope of the target to which the rule applies. Valid values:
        # - ALL: all assets
        # - Other values: the key of the asset scope selected by using the asset selection component
        self.target_value = target_value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.config_id is not None:
            result['ConfigId'] = self.config_id

        if self.event_name is not None:
            result['EventName'] = self.event_name

        if self.field is not None:
            result['Field'] = self.field

        if self.field_value is not None:
            result['FieldValue'] = self.field_value

        if self.operator is not None:
            result['Operator'] = self.operator

        if self.remark is not None:
            result['Remark'] = self.remark

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.source is not None:
            result['Source'] = self.source

        if self.target_type is not None:
            result['TargetType'] = self.target_type

        if self.target_value is not None:
            result['TargetValue'] = self.target_value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConfigId') is not None:
            self.config_id = m.get('ConfigId')

        if m.get('EventName') is not None:
            self.event_name = m.get('EventName')

        if m.get('Field') is not None:
            self.field = m.get('Field')

        if m.get('FieldValue') is not None:
            self.field_value = m.get('FieldValue')

        if m.get('Operator') is not None:
            self.operator = m.get('Operator')

        if m.get('Remark') is not None:
            self.remark = m.get('Remark')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        if m.get('TargetType') is not None:
            self.target_type = m.get('TargetType')

        if m.get('TargetValue') is not None:
            self.target_value = m.get('TargetValue')

        return self

