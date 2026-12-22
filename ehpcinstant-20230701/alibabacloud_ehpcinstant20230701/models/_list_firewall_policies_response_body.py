# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ehpcinstant20230701 import models as main_models
from darabonba.model import DaraModel

class ListFirewallPoliciesResponseBody(DaraModel):
    def __init__(
        self,
        firewall_policies: List[main_models.ListFirewallPoliciesResponseBodyFirewallPolicies] = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The firewall policy array.
        self.firewall_policies = firewall_policies
        # The page number.
        self.page_number = page_number
        # The number of entries per page.
        self.page_size = page_size
        # Id of the request
        self.request_id = request_id
        # The total number of entries that meet the query conditions. This parameter is optional and is not returned by default.
        self.total_count = total_count

    def validate(self):
        if self.firewall_policies:
            for v1 in self.firewall_policies:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['FirewallPolicies'] = []
        if self.firewall_policies is not None:
            for k1 in self.firewall_policies:
                result['FirewallPolicies'].append(k1.to_map() if k1 else None)

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.firewall_policies = []
        if m.get('FirewallPolicies') is not None:
            for k1 in m.get('FirewallPolicies'):
                temp_model = main_models.ListFirewallPoliciesResponseBodyFirewallPolicies()
                self.firewall_policies.append(temp_model.from_map(k1))

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListFirewallPoliciesResponseBodyFirewallPolicies(DaraModel):
    def __init__(
        self,
        create_time: str = None,
        description: str = None,
        firewall_policy_id: str = None,
        name: str = None,
        status: str = None,
        update_time: str = None,
    ):
        # The time when the firewall policy was created.
        self.create_time = create_time
        # The description of the firewall policy.
        self.description = description
        # The ID of the firewall policy.
        self.firewall_policy_id = firewall_policy_id
        # The firewall policy name.
        self.name = name
        # The status of the firewall policy.
        self.status = status
        # The time when the firewall policy was updated.
        self.update_time = update_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.description is not None:
            result['Description'] = self.description

        if self.firewall_policy_id is not None:
            result['FirewallPolicyId'] = self.firewall_policy_id

        if self.name is not None:
            result['Name'] = self.name

        if self.status is not None:
            result['Status'] = self.status

        if self.update_time is not None:
            result['UpdateTime'] = self.update_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('FirewallPolicyId') is not None:
            self.firewall_policy_id = m.get('FirewallPolicyId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('UpdateTime') is not None:
            self.update_time = m.get('UpdateTime')

        return self

