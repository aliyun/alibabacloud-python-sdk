# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ehpcinstant20230701 import models as main_models
from darabonba.model import DaraModel

class ListSchedulingPoliciesResponseBody(DaraModel):
    def __init__(
        self,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        scheduling_policies: List[main_models.ListSchedulingPoliciesResponseBodySchedulingPolicies] = None,
        total_count: int = None,
    ):
        # The current page number.
        self.page_number = page_number
        # The page size.
        self.page_size = page_size
        # Id of the request
        self.request_id = request_id
        # The list of scheduling policies.
        self.scheduling_policies = scheduling_policies
        # The total number of entries that meet the request conditions. This parameter is optional and is not returned by default.
        self.total_count = total_count

    def validate(self):
        if self.scheduling_policies:
            for v1 in self.scheduling_policies:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        result['SchedulingPolicies'] = []
        if self.scheduling_policies is not None:
            for k1 in self.scheduling_policies:
                result['SchedulingPolicies'].append(k1.to_map() if k1 else None)

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        self.scheduling_policies = []
        if m.get('SchedulingPolicies') is not None:
            for k1 in m.get('SchedulingPolicies'):
                temp_model = main_models.ListSchedulingPoliciesResponseBodySchedulingPolicies()
                self.scheduling_policies.append(temp_model.from_map(k1))

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListSchedulingPoliciesResponseBodySchedulingPolicies(DaraModel):
    def __init__(
        self,
        create_time: str = None,
        name: str = None,
        scheduling_policy_id: str = None,
    ):
        # The creation time.
        self.create_time = create_time
        # The name of the scheduling policy.
        self.name = name
        # The ID of the scheduling policy.
        self.scheduling_policy_id = scheduling_policy_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.name is not None:
            result['Name'] = self.name

        if self.scheduling_policy_id is not None:
            result['SchedulingPolicyId'] = self.scheduling_policy_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('SchedulingPolicyId') is not None:
            self.scheduling_policy_id = m.get('SchedulingPolicyId')

        return self

