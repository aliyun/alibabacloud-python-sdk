# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeDomainRuleGroupResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        rule_group_id: int = None,
        waf_ai_status: int = None,
    ):
        # The ID of the request.
        self.request_id = request_id
        # The ID of the protection rule group bound to the domain name. Valid values:
        # 
        # - **1011**: the built-in strict rule group of WAF.
        # - **1012**: the built-in medium rule group of WAF.
        # - **1013**: the built-in loose rule group of WAF.
        # 
        # Other values indicate the IDs of custom rule groups.
        self.rule_group_id = rule_group_id
        # The status of the intelligent rule hosting feature. Valid values:
        # 
        # - **0**: disabled.
        # - **1**: enabled.
        self.waf_ai_status = waf_ai_status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.rule_group_id is not None:
            result['RuleGroupId'] = self.rule_group_id

        if self.waf_ai_status is not None:
            result['WafAiStatus'] = self.waf_ai_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('RuleGroupId') is not None:
            self.rule_group_id = m.get('RuleGroupId')

        if m.get('WafAiStatus') is not None:
            self.waf_ai_status = m.get('WafAiStatus')

        return self

