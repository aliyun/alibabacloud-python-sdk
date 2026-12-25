# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class SyncAlertRulesByGroupResponseBody(DaraModel):
    def __init__(
        self,
        data: List[main_models.SyncAlertRulesByGroupResponseBodyData] = None,
        request_id: str = None,
    ):
        # The list of alert rules that are created or updated in the current synchronization.
        self.data = data
        # Id of the request
        self.request_id = request_id

    def validate(self):
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['data'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data = []
        if m.get('data') is not None:
            for k1 in m.get('data'):
                temp_model = main_models.SyncAlertRulesByGroupResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class SyncAlertRulesByGroupResponseBodyData(DaraModel):
    def __init__(
        self,
        alert_rule_id: str = None,
        display_name: str = None,
        enabled: bool = None,
        group: str = None,
        level: str = None,
        status: str = None,
    ):
        # The unique identifier of the alert rule.
        self.alert_rule_id = alert_rule_id
        # The display name of the alert rule in the synchronization result.
        self.display_name = display_name
        # The enabling status of the alert rule after synchronization. A value of `true` indicates that the rule is enabled. A value of `false` indicates that the rule is disabled.
        self.enabled = enabled
        # The name of the group to which the alert rule belongs.
        self.group = group
        # The severity level of the alert rule. For example, `WARNING` indicates a warning alert.
        self.level = level
        # The status of the alert rule. The initial status of a newly created rule is `Ok`.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alert_rule_id is not None:
            result['alertRuleId'] = self.alert_rule_id

        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.enabled is not None:
            result['enabled'] = self.enabled

        if self.group is not None:
            result['group'] = self.group

        if self.level is not None:
            result['level'] = self.level

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('alertRuleId') is not None:
            self.alert_rule_id = m.get('alertRuleId')

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('group') is not None:
            self.group = m.get('group')

        if m.get('level') is not None:
            self.level = m.get('level')

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

