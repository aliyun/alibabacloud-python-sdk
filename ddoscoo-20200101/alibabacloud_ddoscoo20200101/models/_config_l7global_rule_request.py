# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ConfigL7GlobalRuleRequest(DaraModel):
    def __init__(
        self,
        domain: str = None,
        rule_attr: str = None,
    ):
        # The domain name of the website service.
        # 
        # This parameter is required.
        self.domain = domain
        # Configures the actions and enabling status of global template rules. The value is a string converted from a JSON struct array. The JSON struct contains the following fields:
        # 
        #  - **RuleId**: String | Required | The rule ID.
        #  - **Action**: String | Required | The action of the rule. Valid values:
        #     - **block**: Block.
        #     - **watch**: Monitor.
        #     - **challenge**: JavaScript Challenge.
        #  - **Enabled**: Integer | Required | Specifies whether the rule is enabled. Valid values:
        #     - **1**: enables the rule.
        #     - **0**: disables the rule.
        # 
        # This parameter is required.
        self.rule_attr = rule_attr

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.domain is not None:
            result['Domain'] = self.domain

        if self.rule_attr is not None:
            result['RuleAttr'] = self.rule_attr

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Domain') is not None:
            self.domain = m.get('Domain')

        if m.get('RuleAttr') is not None:
            self.rule_attr = m.get('RuleAttr')

        return self

