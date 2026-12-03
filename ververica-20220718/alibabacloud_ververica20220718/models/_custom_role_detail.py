# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ververica20220718 import models as main_models
from darabonba.model import DaraModel

class CustomRoleDetail(DaraModel):
    def __init__(
        self,
        created_at: int = None,
        denied_policies: List[main_models.CustomRoleDetailDeniedPolicies] = None,
        description: str = None,
        modified_at: int = None,
        namespace: str = None,
        policies: List[main_models.CustomRoleDetailPolicies] = None,
        pre_defined: bool = None,
        role_id: str = None,
        role_name: str = None,
        workspace: str = None,
    ):
        # The creation time. The value is a UNIX timestamp in seconds.
        self.created_at = created_at
        # The directly assigned denied permissions, without expanding sub-policies.
        self.denied_policies = denied_policies
        # The role description.
        self.description = description
        # The last modified time. The value is a UNIX timestamp in seconds.
        self.modified_at = modified_at
        # The namespace.
        self.namespace = namespace
        # The complete set of effective (accepted) permissions, including directly assigned items (source is DIRECT) and items introduced by expanding sub-policies (source is SUB_POLICY).
        self.policies = policies
        # Specifies whether the role is predefined.
        self.pre_defined = pre_defined
        # The role ID.
        self.role_id = role_id
        # The role name.
        # 
        # This parameter is required.
        self.role_name = role_name
        # The workspace ID.
        self.workspace = workspace

    def validate(self):
        if self.denied_policies:
            for v1 in self.denied_policies:
                 if v1:
                    v1.validate()
        if self.policies:
            for v1 in self.policies:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.created_at is not None:
            result['createdAt'] = self.created_at

        result['deniedPolicies'] = []
        if self.denied_policies is not None:
            for k1 in self.denied_policies:
                result['deniedPolicies'].append(k1.to_map() if k1 else None)

        if self.description is not None:
            result['description'] = self.description

        if self.modified_at is not None:
            result['modifiedAt'] = self.modified_at

        if self.namespace is not None:
            result['namespace'] = self.namespace

        result['policies'] = []
        if self.policies is not None:
            for k1 in self.policies:
                result['policies'].append(k1.to_map() if k1 else None)

        if self.pre_defined is not None:
            result['preDefined'] = self.pre_defined

        if self.role_id is not None:
            result['roleId'] = self.role_id

        if self.role_name is not None:
            result['roleName'] = self.role_name

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        self.denied_policies = []
        if m.get('deniedPolicies') is not None:
            for k1 in m.get('deniedPolicies'):
                temp_model = main_models.CustomRoleDetailDeniedPolicies()
                self.denied_policies.append(temp_model.from_map(k1))

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('modifiedAt') is not None:
            self.modified_at = m.get('modifiedAt')

        if m.get('namespace') is not None:
            self.namespace = m.get('namespace')

        self.policies = []
        if m.get('policies') is not None:
            for k1 in m.get('policies'):
                temp_model = main_models.CustomRoleDetailPolicies()
                self.policies.append(temp_model.from_map(k1))

        if m.get('preDefined') is not None:
            self.pre_defined = m.get('preDefined')

        if m.get('roleId') is not None:
            self.role_id = m.get('roleId')

        if m.get('roleName') is not None:
            self.role_name = m.get('roleName')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

class CustomRoleDetailPolicies(DaraModel):
    def __init__(
        self,
        policy_id: str = None,
        policy_name: str = None,
        source: str = None,
    ):
        # The policy ID.
        self.policy_id = policy_id
        # The policy name.
        self.policy_name = policy_name
        # The permission source. Valid values:
        # - DIRECT: directly assigned
        # - SUB_POLICY: introduced by recursively expanding sub-policies of directly assigned policies
        self.source = source

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.policy_id is not None:
            result['policyId'] = self.policy_id

        if self.policy_name is not None:
            result['policyName'] = self.policy_name

        if self.source is not None:
            result['source'] = self.source

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('policyId') is not None:
            self.policy_id = m.get('policyId')

        if m.get('policyName') is not None:
            self.policy_name = m.get('policyName')

        if m.get('source') is not None:
            self.source = m.get('source')

        return self

class CustomRoleDetailDeniedPolicies(DaraModel):
    def __init__(
        self,
        policy_id: str = None,
        policy_name: str = None,
    ):
        # The policy ID.
        self.policy_id = policy_id
        # The policy name.
        self.policy_name = policy_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.policy_id is not None:
            result['policyId'] = self.policy_id

        if self.policy_name is not None:
            result['policyName'] = self.policy_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('policyId') is not None:
            self.policy_id = m.get('policyId')

        if m.get('policyName') is not None:
            self.policy_name = m.get('policyName')

        return self

