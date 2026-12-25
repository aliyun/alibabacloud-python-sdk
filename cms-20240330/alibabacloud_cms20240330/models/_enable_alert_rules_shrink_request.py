# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class EnableAlertRulesShrinkRequest(DaraModel):
    def __init__(
        self,
        alert_rule_ids_shrink: str = None,
        partition_key: str = None,
    ):
        # The list of unique IDs of the alert rules.
        # 
        # This parameter is required.
        self.alert_rule_ids_shrink = alert_rule_ids_shrink
        # The partition key to which the alert rules belong. If you specify a non-blank value, the system searches for each rule ID in alertRuleIds and matches the partition key in the rule record. If you omit this parameter or specify a blank value, the system searches only by rule ID.
        self.partition_key = partition_key

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alert_rule_ids_shrink is not None:
            result['alertRuleIds'] = self.alert_rule_ids_shrink

        if self.partition_key is not None:
            result['partitionKey'] = self.partition_key

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('alertRuleIds') is not None:
            self.alert_rule_ids_shrink = m.get('alertRuleIds')

        if m.get('partitionKey') is not None:
            self.partition_key = m.get('partitionKey')

        return self

