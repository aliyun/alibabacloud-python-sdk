# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeFirewallPolicyRequest(DaraModel):
    def __init__(
        self,
        firewall_policy_id: str = None,
    ):
        # The ID of the firewall policy.
        self.firewall_policy_id = firewall_policy_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.firewall_policy_id is not None:
            result['FirewallPolicyId'] = self.firewall_policy_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FirewallPolicyId') is not None:
            self.firewall_policy_id = m.get('FirewallPolicyId')

        return self

