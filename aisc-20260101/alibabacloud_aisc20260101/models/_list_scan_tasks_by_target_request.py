# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListScanTasksByTargetRequest(DaraModel):
    def __init__(
        self,
        page_number: str = None,
        page_size: str = None,
        sample_level: str = None,
        scan_type: str = None,
        target_id: str = None,
        task_status: str = None,
    ):
        # The page number. Pages start from 1. If the value is less than 1, it is normalized to 1.
        # 
        # This parameter is required.
        self.page_number = page_number
        # The number of entries per page. Default value: 10. Maximum value: 100. If the value is greater than 100, it is clamped to 100. If the value is less than 1, a 400 error is returned.
        # 
        # This parameter is required.
        self.page_size = page_size
        # Filters tasks by detection intensity. If this parameter is not specified, tasks are not filtered by intensity.
        self.sample_level = sample_level
        # Filters tasks by scan mode. If this parameter is not specified, tasks of all modes are returned.
        self.scan_type = scan_type
        # The unique identifier of the scan target. Only tasks under this target are queried. If the target does not exist or does not belong to the current tenant, a 400 error is returned.
        # 
        # This parameter is required.
        self.target_id = target_id
        # Filters tasks by task status. If this parameter is not specified, tasks of all statuses are returned.
        self.task_status = task_status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.sample_level is not None:
            result['SampleLevel'] = self.sample_level

        if self.scan_type is not None:
            result['ScanType'] = self.scan_type

        if self.target_id is not None:
            result['TargetId'] = self.target_id

        if self.task_status is not None:
            result['TaskStatus'] = self.task_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('SampleLevel') is not None:
            self.sample_level = m.get('SampleLevel')

        if m.get('ScanType') is not None:
            self.scan_type = m.get('ScanType')

        if m.get('TargetId') is not None:
            self.target_id = m.get('TargetId')

        if m.get('TaskStatus') is not None:
            self.task_status = m.get('TaskStatus')

        return self

