# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateAlertRuleResponseBody(DaraModel):
    def __init__(
        self,
        alert_rule_id: str = None,
        request_id: str = None,
    ):
        # The unique ID of the newly created alert rule.
        self.alert_rule_id = alert_rule_id
        # Id of the request
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alert_rule_id is not None:
            result['alertRuleId'] = self.alert_rule_id

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('alertRuleId') is not None:
            self.alert_rule_id = m.get('alertRuleId')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

