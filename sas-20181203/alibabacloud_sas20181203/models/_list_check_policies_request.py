# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ListCheckPoliciesRequest(DaraModel):
    def __init__(
        self,
        check_types: List[str] = None,
        current_page: int = None,
        dependent_policy_id: int = None,
        lang: str = None,
        page_size: int = None,
        policy_id: int = None,
        policy_show_name: str = None,
        policy_type: str = None,
        resource_directory_account_id: int = None,
        type: str = None,
    ):
        # The types of policies to query. By default, both custom and system predefined policies are queried.
        self.check_types = check_types
        # The page number of the page to return. Pages start from page **1**. Default value: **1**.
        self.current_page = current_page
        # The ID of the associated parent policy.
        # The dependency hierarchy from lowest to highest is section > requirement > standard.
        self.dependent_policy_id = dependent_policy_id
        # The language of the request and response. Default value: **zh**. Valid values:
        # - **zh**: Chinese.
        # - **en**: English.
        self.lang = lang
        # The number of check item entries displayed per page during paging in a paged query. Default value: **50**, which indicates that 50 check item entries are displayed per page.
        self.page_size = page_size
        # The ID of the added classification setting.
        self.policy_id = policy_id
        # The name of the added classification setting.
        self.policy_show_name = policy_show_name
        # The policy type of the custom check item rule. Valid values:
        # - **STANDARD**: standard.
        # - **REQUIREMENT**: requirement.
        # - **SECTION**: section.
        # 
        # This parameter is required.
        self.policy_type = policy_type
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain the value of this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The name of the associated policy category. This parameter is required when PolicyType is set to STANDARD. Valid values:
        # - **AISPM**: AI security posture management (AI-SPM).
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
        if self.check_types is not None:
            result['CheckTypes'] = self.check_types

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.dependent_policy_id is not None:
            result['DependentPolicyId'] = self.dependent_policy_id

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.policy_id is not None:
            result['PolicyId'] = self.policy_id

        if self.policy_show_name is not None:
            result['PolicyShowName'] = self.policy_show_name

        if self.policy_type is not None:
            result['PolicyType'] = self.policy_type

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CheckTypes') is not None:
            self.check_types = m.get('CheckTypes')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('DependentPolicyId') is not None:
            self.dependent_policy_id = m.get('DependentPolicyId')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('PolicyId') is not None:
            self.policy_id = m.get('PolicyId')

        if m.get('PolicyShowName') is not None:
            self.policy_show_name = m.get('PolicyShowName')

        if m.get('PolicyType') is not None:
            self.policy_type = m.get('PolicyType')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

