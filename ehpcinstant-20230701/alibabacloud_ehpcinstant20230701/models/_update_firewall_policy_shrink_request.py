# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateFirewallPolicyShrinkRequest(DaraModel):
    def __init__(
        self,
        description: str = None,
        firewall_policy_id: str = None,
        firewall_rules_shrink: str = None,
        name: str = None,
    ):
        # The description of the firewall policy.
        self.description = description
        # The firewall policy ID.
        self.firewall_policy_id = firewall_policy_id
        # The array of firewall policy rules.
        self.firewall_rules_shrink = firewall_rules_shrink
        # The firewall policy name.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.firewall_policy_id is not None:
            result['FirewallPolicyId'] = self.firewall_policy_id

        if self.firewall_rules_shrink is not None:
            result['FirewallRules'] = self.firewall_rules_shrink

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('FirewallPolicyId') is not None:
            self.firewall_policy_id = m.get('FirewallPolicyId')

        if m.get('FirewallRules') is not None:
            self.firewall_rules_shrink = m.get('FirewallRules')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

