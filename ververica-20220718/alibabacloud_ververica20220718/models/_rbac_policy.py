# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class RbacPolicy(DaraModel):
    def __init__(
        self,
        description: str = None,
        policy_id: str = None,
        policy_name: str = None,
        state: str = None,
        sub_policies: List[str] = None,
    ):
        # The policy description.
        self.description = description
        # The policy ID.
        # 
        # This parameter is required.
        self.policy_id = policy_id
        # The policy name, which is a globally unique identifier, such as SECURITY__LIST_CUSTOM_ROLES.
        # 
        # This parameter is required.
        self.policy_name = policy_name
        # The policy status. Valid values: ENABLE: Enabled. DISABLE: Disabled.
        self.state = state
        # The set of sub-policy names contained in this policy. Having this policy implicitly grants these sub-policies.
        self.sub_policies = sub_policies

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['description'] = self.description

        if self.policy_id is not None:
            result['policyId'] = self.policy_id

        if self.policy_name is not None:
            result['policyName'] = self.policy_name

        if self.state is not None:
            result['state'] = self.state

        if self.sub_policies is not None:
            result['subPolicies'] = self.sub_policies

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('policyId') is not None:
            self.policy_id = m.get('policyId')

        if m.get('policyName') is not None:
            self.policy_name = m.get('policyName')

        if m.get('state') is not None:
            self.state = m.get('state')

        if m.get('subPolicies') is not None:
            self.sub_policies = m.get('subPolicies')

        return self

