# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20190101 import models as main_models
from darabonba.model import DaraModel

class DescribeIntelligentGuardTaskInstanceResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: List[main_models.DescribeIntelligentGuardTaskInstanceResponseBodyData] = None,
        message: str = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        success: bool = None,
        total: int = None,
    ):
        # The business status code. The value is `200` if the query is successful.
        self.code = code
        # The list of instances protected by the intelligent protection task returned on the current page. Each record contains the instance information and the task status for each protection type.
        self.data = data
        # The message returned by the API. The value is `success` if the query is successful.
        self.message = message
        # The page number returned in the current query.
        self.page_number = page_number
        # The number of entries returned per page in the current query. The instance IDs are deduplicated.
        self.page_size = page_size
        # Id of the request
        self.request_id = request_id
        # Indicates whether the query is successful. A value of `true` indicates success, and a value of `false` indicates failure.
        self.success = success
        # The total number of instances that meet the filter conditions. The instance IDs are deduplicated.
        self.total = total

    def validate(self):
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        result['Data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['Data'].append(k1.to_map() if k1 else None)

        if self.message is not None:
            result['Message'] = self.message

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        if self.total is not None:
            result['Total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        self.data = []
        if m.get('Data') is not None:
            for k1 in m.get('Data'):
                temp_model = main_models.DescribeIntelligentGuardTaskInstanceResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('Total') is not None:
            self.total = m.get('Total')

        return self

class DescribeIntelligentGuardTaskInstanceResponseBodyData(DaraModel):
    def __init__(
        self,
        category: str = None,
        description: str = None,
        guard_status: List[main_models.DescribeIntelligentGuardTaskInstanceResponseBodyDataGuardStatus] = None,
        instance: str = None,
        region_id: str = None,
        task_id: str = None,
    ):
        # The category of the Alibaba Cloud service to which the instance belongs.
        self.category = category
        # The description of the instance recorded when the instance is added to the intelligent protection task.
        self.description = description
        # The list of protection statuses for the instance under the task. Each item corresponds to a protection type.
        self.guard_status = guard_status
        # The ID of the instance protected by the intelligent protection task.
        self.instance = instance
        # The ID of the region where the instance resides.
        self.region_id = region_id
        # The ID (UUID) of the intelligent protection task to which the instance belongs. You can use this value as the `TaskId` in a query request.
        self.task_id = task_id

    def validate(self):
        if self.guard_status:
            for v1 in self.guard_status:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.category is not None:
            result['Category'] = self.category

        if self.description is not None:
            result['Description'] = self.description

        result['GuardStatus'] = []
        if self.guard_status is not None:
            for k1 in self.guard_status:
                result['GuardStatus'].append(k1.to_map() if k1 else None)

        if self.instance is not None:
            result['Instance'] = self.instance

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Category') is not None:
            self.category = m.get('Category')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        self.guard_status = []
        if m.get('GuardStatus') is not None:
            for k1 in m.get('GuardStatus'):
                temp_model = main_models.DescribeIntelligentGuardTaskInstanceResponseBodyDataGuardStatus()
                self.guard_status.append(temp_model.from_map(k1))

        if m.get('Instance') is not None:
            self.instance = m.get('Instance')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        return self

class DescribeIntelligentGuardTaskInstanceResponseBodyDataGuardStatus(DaraModel):
    def __init__(
        self,
        guard_type: str = None,
        job_id: str = None,
        status: str = None,
    ):
        # The identifier of the protection type corresponding to the status record.
        self.guard_type = guard_type
        # The ID of the downstream protection job corresponding to the protection type.
        self.job_id = job_id
        # The task status of the protection type. A value of `running` indicates that the task is running, `stop` indicates that the task is stopped, and `fail` indicates that the task failed.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.guard_type is not None:
            result['GuardType'] = self.guard_type

        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GuardType') is not None:
            self.guard_type = m.get('GuardType')

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

