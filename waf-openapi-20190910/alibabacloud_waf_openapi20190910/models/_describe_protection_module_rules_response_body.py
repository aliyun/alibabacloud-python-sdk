# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_waf_openapi20190910 import models as main_models
from darabonba.model import DaraModel

class DescribeProtectionModuleRulesResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        rules: List[main_models.DescribeProtectionModuleRulesResponseBodyRules] = None,
        total_count: int = None,
    ):
        # The ID of the request.
        self.request_id = request_id
        # The rule configuration information, including the rule ID, creation time, and status.
        self.rules = rules
        # The total number of queried rule configurations.
        self.total_count = total_count

    def validate(self):
        if self.rules:
            for v1 in self.rules:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        result['Rules'] = []
        if self.rules is not None:
            for k1 in self.rules:
                result['Rules'].append(k1.to_map() if k1 else None)

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        self.rules = []
        if m.get('Rules') is not None:
            for k1 in m.get('Rules'):
                temp_model = main_models.DescribeProtectionModuleRulesResponseBodyRules()
                self.rules.append(temp_model.from_map(k1))

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class DescribeProtectionModuleRulesResponseBodyRules(DaraModel):
    def __init__(
        self,
        content: Dict[str, Any] = None,
        rule_id: int = None,
        status: int = None,
        time: int = None,
        version: int = None,
    ):
        # The configuration content of the rule, which is converted into a JSON string constructed by a series of parameters.
        # 
        # > The specific parameters involved vary based on the specified protection feature module configuration (**DefenseType**). For more information, see the specific description of the **Content** parameter.
        self.content = content
        # The ID of the rule.
        self.rule_id = rule_id
        # The status of the rule. Valid values:
        # 
        # - **0**: disabled.
        # 
        # - **1**: enabled.
        self.status = status
        # The time when the rule was created. The value is a UNIX timestamp. Unit: seconds.
        self.time = time
        # The version number of the current rule configuration.
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['Content'] = self.content

        if self.rule_id is not None:
            result['RuleId'] = self.rule_id

        if self.status is not None:
            result['Status'] = self.status

        if self.time is not None:
            result['Time'] = self.time

        if self.version is not None:
            result['Version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Content') is not None:
            self.content = m.get('Content')

        if m.get('RuleId') is not None:
            self.rule_id = m.get('RuleId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Time') is not None:
            self.time = m.get('Time')

        if m.get('Version') is not None:
            self.version = m.get('Version')

        return self

