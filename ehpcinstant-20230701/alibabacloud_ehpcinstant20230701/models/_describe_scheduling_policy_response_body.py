# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeSchedulingPolicyResponseBody(DaraModel):
    def __init__(
        self,
        allocation_policy: str = None,
        create_time: str = None,
        name: str = None,
        request_id: str = None,
        scheduling_policy_id: str = None,
        time_out: int = None,
    ):
        # The inventory allocation policy.
        self.allocation_policy = allocation_policy
        # The creation time.
        self.create_time = create_time
        # The name of the scheduling policy.
        self.name = name
        # Id of the request
        self.request_id = request_id
        # The ID of the scheduling policy.
        self.scheduling_policy_id = scheduling_policy_id
        # The job queue timeout period, in minutes.
        self.time_out = time_out

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.allocation_policy is not None:
            result['AllocationPolicy'] = self.allocation_policy

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.name is not None:
            result['Name'] = self.name

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.scheduling_policy_id is not None:
            result['SchedulingPolicyId'] = self.scheduling_policy_id

        if self.time_out is not None:
            result['TimeOut'] = self.time_out

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AllocationPolicy') is not None:
            self.allocation_policy = m.get('AllocationPolicy')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('SchedulingPolicyId') is not None:
            self.scheduling_policy_id = m.get('SchedulingPolicyId')

        if m.get('TimeOut') is not None:
            self.time_out = m.get('TimeOut')

        return self

