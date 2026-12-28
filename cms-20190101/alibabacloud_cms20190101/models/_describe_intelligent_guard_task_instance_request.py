# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeIntelligentGuardTaskInstanceRequest(DaraModel):
    def __init__(
        self,
        guard_type: str = None,
        instance_id: str = None,
        page_number: int = None,
        page_size: int = None,
        task_id: str = None,
    ):
        # The identifier of the protection type, which is used to filter instances that have protection records of this type. The returned list of protection statuses may still include other protection types for the instance.
        self.guard_type = guard_type
        # The ID of the protected instance, which is used to filter the specific instance.
        self.instance_id = instance_id
        # The page number to return. Pages start from 1. Default value: 1.
        self.page_number = page_number
        # The maximum number of instance IDs to return per page. The instance IDs are deduplicated before pagination. Default value: 10.
        self.page_size = page_size
        # The ID (UUID) of the intelligent protection task, which is used to filter the instances protected by the task.
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.guard_type is not None:
            result['GuardType'] = self.guard_type

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GuardType') is not None:
            self.guard_type = m.get('GuardType')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        return self

