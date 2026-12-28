# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ExportAlertRulesRequest(DaraModel):
    def __init__(
        self,
        alert_rule_ids: List[str] = None,
        format: str = None,
    ):
        # The list of alert rule IDs to be exported. The query parameter uses a JSON array, and each element is a string.
        # 
        # This parameter is required.
        self.alert_rule_ids = alert_rule_ids
        # The export format of the alert rules. The value is case-insensitive. By default, `json` is used to export rules. If you set this parameter to `yaml`, an empty list is returned. Other values result in a parameter error.
        self.format = format

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alert_rule_ids is not None:
            result['alertRuleIds'] = self.alert_rule_ids

        if self.format is not None:
            result['format'] = self.format

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('alertRuleIds') is not None:
            self.alert_rule_ids = m.get('alertRuleIds')

        if m.get('format') is not None:
            self.format = m.get('format')

        return self

