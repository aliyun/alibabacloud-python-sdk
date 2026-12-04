# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class ListCheckPoliciesResponseBody(DaraModel):
    def __init__(
        self,
        page_info: main_models.ListCheckPoliciesResponseBodyPageInfo = None,
        policies: List[main_models.ListCheckPoliciesResponseBodyPolicies] = None,
        request_id: str = None,
    ):
        # The pagination information of the query result.
        self.page_info = page_info
        # The list of policies.
        self.policies = policies
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        if self.page_info:
            self.page_info.validate()
        if self.policies:
            for v1 in self.policies:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.page_info is not None:
            result['PageInfo'] = self.page_info.to_map()

        result['Policies'] = []
        if self.policies is not None:
            for k1 in self.policies:
                result['Policies'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PageInfo') is not None:
            temp_model = main_models.ListCheckPoliciesResponseBodyPageInfo()
            self.page_info = temp_model.from_map(m.get('PageInfo'))

        self.policies = []
        if m.get('Policies') is not None:
            for k1 in m.get('Policies'):
                temp_model = main_models.ListCheckPoliciesResponseBodyPolicies()
                self.policies.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListCheckPoliciesResponseBodyPolicies(DaraModel):
    def __init__(
        self,
        check_type: str = None,
        dependent_policy_id: int = None,
        policy_id: int = None,
        policy_show_name: str = None,
        policy_type: str = None,
        type: str = None,
    ):
        # The source type of the Threat Detection Service check item. Valid values:
        # - **CUSTOM**: user-defined.
        # - **SYSTEM**: predefined by Threat Detection Service.
        self.check_type = check_type
        # The ID of the associated parent policy.
        # The dependency hierarchy from lowest to highest is section > requirement > standard.
        self.dependent_policy_id = dependent_policy_id
        # The ID of the policy.
        self.policy_id = policy_id
        # The name of the custom policy.
        self.policy_show_name = policy_show_name
        # The policy type of the custom check item rule. Valid values:
        # - **STANDARD**: standard.
        # - **REQUIREMENT**: requirement.
        # - **SECTION**: section.
        self.policy_type = policy_type
        # The name of the associated policy category. This parameter is required when PolicyType is set to STANDARD. Valid values:
        # - **AISPM**: AI security posture management (AI-SPM).
        # - **KISPM**: Kubernetes security posture management (KSPM).
        # - **IDENTITY_PERMISSION**: identity and permission management (CIEM).
        # - **RISK**: security risk.
        # - **COMPLIANCE**: compliance risk.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.check_type is not None:
            result['CheckType'] = self.check_type

        if self.dependent_policy_id is not None:
            result['DependentPolicyId'] = self.dependent_policy_id

        if self.policy_id is not None:
            result['PolicyId'] = self.policy_id

        if self.policy_show_name is not None:
            result['PolicyShowName'] = self.policy_show_name

        if self.policy_type is not None:
            result['PolicyType'] = self.policy_type

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CheckType') is not None:
            self.check_type = m.get('CheckType')

        if m.get('DependentPolicyId') is not None:
            self.dependent_policy_id = m.get('DependentPolicyId')

        if m.get('PolicyId') is not None:
            self.policy_id = m.get('PolicyId')

        if m.get('PolicyShowName') is not None:
            self.policy_show_name = m.get('PolicyShowName')

        if m.get('PolicyType') is not None:
            self.policy_type = m.get('PolicyType')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class ListCheckPoliciesResponseBodyPageInfo(DaraModel):
    def __init__(
        self,
        count: str = None,
        current_page: int = None,
        page_size: int = None,
        total_count: int = None,
    ):
        # The number of data entries displayed on the current page during paging in a paged query.
        self.count = count
        # The current page number.
        self.current_page = current_page
        # The maximum number of data entries displayed per page during paging in a paged query.
        self.page_size = page_size
        # The total number of policies returned.
        self.total_count = total_count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.count is not None:
            result['Count'] = self.count

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Count') is not None:
            self.count = m.get('Count')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

