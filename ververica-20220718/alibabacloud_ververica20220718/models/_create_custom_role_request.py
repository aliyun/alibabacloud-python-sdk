# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class CreateCustomRoleRequest(DaraModel):
    def __init__(
        self,
        denied_policy_ids: List[str] = None,
        description: str = None,
        policy_ids: List[str] = None,
        role_name: str = None,
    ):
        # The list of policy IDs denied to the role.
        self.denied_policy_ids = denied_policy_ids
        # The description of the role.
        self.description = description
        # The list of policy IDs granted to the role.
        # 
        # This parameter is required.
        self.policy_ids = policy_ids
        # The name of the role.
        # 
        # This parameter is required.
        self.role_name = role_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.denied_policy_ids is not None:
            result['deniedPolicyIds'] = self.denied_policy_ids

        if self.description is not None:
            result['description'] = self.description

        if self.policy_ids is not None:
            result['policyIds'] = self.policy_ids

        if self.role_name is not None:
            result['roleName'] = self.role_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('deniedPolicyIds') is not None:
            self.denied_policy_ids = m.get('deniedPolicyIds')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('policyIds') is not None:
            self.policy_ids = m.get('policyIds')

        if m.get('roleName') is not None:
            self.role_name = m.get('roleName')

        return self

