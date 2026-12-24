# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_imm20200930 import models as main_models
from darabonba.model import DaraModel

class ListTasksRequest(DaraModel):
    def __init__(
        self,
        end_time_range: main_models.TimeRange = None,
        max_results: int = None,
        next_token: str = None,
        order: str = None,
        project_name: str = None,
        request_definition: bool = None,
        sort: str = None,
        start_time_range: main_models.TimeRange = None,
        status: str = None,
        tag_selector: str = None,
        task_types: List[str] = None,
    ):
        # The time range for the task end time. You can use this parameter to filter tasks that ended within a specific time period.
        self.end_time_range = end_time_range
        # The maximum number of tasks to return. Valid values: 1 to 100. Default value: 100.
        self.max_results = max_results
        # The pagination token.
        # 
        # If the total number of files exceeds the specified MaxResults value, this token is used for pagination. The list of file information is returned in lexicographical order starting from the NextToken.
        # 
        # > Leave this parameter empty when you call this operation for the first time in a query.
        self.next_token = next_token
        # The sort order. Valid values:
        # 
        # - asc (default): ascending order
        # 
        # - desc: descending order
        self.order = order
        # The name of the project. For more information about how to obtain the project name, see [Create a project](https://help.aliyun.com/document_detail/478153.html).
        # 
        # This parameter is required.
        self.project_name = project_name
        # Specifies whether to return the initial request parameters used to create the task. Default value: false.
        self.request_definition = request_definition
        # The sorting rules for the returned node information list. Valid values:
        # 
        # - TaskId (default): the node ID.
        # 
        # - StartTime: the node start time.
        # 
        # - EndTime: the node end time.
        self.sort = sort
        # The time range for the task start time. You can use this parameter to filter tasks that started within a specific time period.
        self.start_time_range = start_time_range
        # The running status of the task. Valid values:
        # 
        # - Running: The task is running.
        # 
        # - Succeeded: The task execution succeeded.
        # 
        # - Failed: The task execution failed.
        self.status = status
        # The custom task tag. If you specified the Tag parameter when creating a task, you can use this parameter to search for the task.
        self.tag_selector = tag_selector
        # The list of task types to query.
        self.task_types = task_types

    def validate(self):
        if self.end_time_range:
            self.end_time_range.validate()
        if self.start_time_range:
            self.start_time_range.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_time_range is not None:
            result['EndTimeRange'] = self.end_time_range.to_map()

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.order is not None:
            result['Order'] = self.order

        if self.project_name is not None:
            result['ProjectName'] = self.project_name

        if self.request_definition is not None:
            result['RequestDefinition'] = self.request_definition

        if self.sort is not None:
            result['Sort'] = self.sort

        if self.start_time_range is not None:
            result['StartTimeRange'] = self.start_time_range.to_map()

        if self.status is not None:
            result['Status'] = self.status

        if self.tag_selector is not None:
            result['TagSelector'] = self.tag_selector

        if self.task_types is not None:
            result['TaskTypes'] = self.task_types

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndTimeRange') is not None:
            temp_model = main_models.TimeRange()
            self.end_time_range = temp_model.from_map(m.get('EndTimeRange'))

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('Order') is not None:
            self.order = m.get('Order')

        if m.get('ProjectName') is not None:
            self.project_name = m.get('ProjectName')

        if m.get('RequestDefinition') is not None:
            self.request_definition = m.get('RequestDefinition')

        if m.get('Sort') is not None:
            self.sort = m.get('Sort')

        if m.get('StartTimeRange') is not None:
            temp_model = main_models.TimeRange()
            self.start_time_range = temp_model.from_map(m.get('StartTimeRange'))

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TagSelector') is not None:
            self.tag_selector = m.get('TagSelector')

        if m.get('TaskTypes') is not None:
            self.task_types = m.get('TaskTypes')

        return self

