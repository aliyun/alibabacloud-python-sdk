# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from darabonba.model import DaraModel

class AuditRuleConfig(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
        id: str = None,
        name: str = None,
        revision: int = None,
        rule_group: str = None,
        rule_json: Dict[str, Any] = None,
        rule_kind: str = None,
    ):
        # Specifies whether the entire policy is enabled. When disabled, the specific configuration is retained.
        # 
        # This parameter is required.
        self.enabled = enabled
        # The unique and stable business identifier within the workspace.
        # 
        # This parameter is required.
        self.id = id
        # The display name, which must be 1 to 80 characters in length. The names of built-in policies are provided by the folder.
        # 
        # This parameter is required.
        self.name = name
        # The version number maintained by the server. The value is 0 for unsaved built-in policies.
        # 
        # This parameter is required.
        self.revision = revision
        # The display group of the policy.
        # 
        # This parameter is required.
        self.rule_group = rule_group
        # The open JSON object. Member names, nested structures, and business validations are defined by the corresponding policy module, and the API transmits them based on the original hierarchy.
        # 
        # This parameter is required.
        self.rule_json = rule_json
        # The policy type returned by the server. Valid values: builtIn: built-in policy, custom: custom policy.
        # 
        # This parameter is required.
        self.rule_kind = rule_kind

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enabled is not None:
            result['enabled'] = self.enabled

        if self.id is not None:
            result['id'] = self.id

        if self.name is not None:
            result['name'] = self.name

        if self.revision is not None:
            result['revision'] = self.revision

        if self.rule_group is not None:
            result['ruleGroup'] = self.rule_group

        if self.rule_json is not None:
            result['ruleJson'] = self.rule_json

        if self.rule_kind is not None:
            result['ruleKind'] = self.rule_kind

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('revision') is not None:
            self.revision = m.get('revision')

        if m.get('ruleGroup') is not None:
            self.rule_group = m.get('ruleGroup')

        if m.get('ruleJson') is not None:
            self.rule_json = m.get('ruleJson')

        if m.get('ruleKind') is not None:
            self.rule_kind = m.get('ruleKind')

        return self

