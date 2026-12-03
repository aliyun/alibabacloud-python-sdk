# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_hdr20170925 import models as main_models
from darabonba.model import DaraModel

class DescribeTasksResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        success: bool = None,
        tasks: main_models.DescribeTasksResponseBodyTasks = None,
        total_count: int = None,
    ):
        # Error code.
        self.code = code
        # Error message.
        self.message = message
        # Page number of the paged query.
        self.page_number = page_number
        # Number of entries per page.
        self.page_size = page_size
        # ID of the request.
        self.request_id = request_id
        # Indicates whether the call succeeded.
        self.success = success
        self.tasks = tasks
        # Total number of entries.
        self.total_count = total_count

    def validate(self):
        if self.tasks:
            self.tasks.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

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

        if self.tasks is not None:
            result['Tasks'] = self.tasks.to_map()

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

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

        if m.get('Tasks') is not None:
            temp_model = main_models.DescribeTasksResponseBodyTasks()
            self.tasks = temp_model.from_map(m.get('Tasks'))

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class DescribeTasksResponseBodyTasks(DaraModel):
    def __init__(
        self,
        task: List[main_models.DescribeTasksResponseBodyTasksTask] = None,
    ):
        self.task = task

    def validate(self):
        if self.task:
            for v1 in self.task:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['task'] = []
        if self.task is not None:
            for k1 in self.task:
                result['task'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.task = []
        if m.get('task') is not None:
            for k1 in m.get('task'):
                temp_model = main_models.DescribeTasksResponseBodyTasksTask()
                self.task.append(temp_model.from_map(k1))

        return self

class DescribeTasksResponseBodyTasksTask(DaraModel):
    def __init__(
        self,
        created_time: int = None,
        name: str = None,
        progress: int = None,
        status_code: str = None,
        target_name: str = None,
        task_id: str = None,
        updated_time: int = None,
    ):
        self.created_time = created_time
        self.name = name
        self.progress = progress
        self.status_code = status_code
        self.target_name = target_name
        self.task_id = task_id
        self.updated_time = updated_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.created_time is not None:
            result['CreatedTime'] = self.created_time

        if self.name is not None:
            result['Name'] = self.name

        if self.progress is not None:
            result['Progress'] = self.progress

        if self.status_code is not None:
            result['StatusCode'] = self.status_code

        if self.target_name is not None:
            result['TargetName'] = self.target_name

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.updated_time is not None:
            result['UpdatedTime'] = self.updated_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreatedTime') is not None:
            self.created_time = m.get('CreatedTime')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Progress') is not None:
            self.progress = m.get('Progress')

        if m.get('StatusCode') is not None:
            self.status_code = m.get('StatusCode')

        if m.get('TargetName') is not None:
            self.target_name = m.get('TargetName')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('UpdatedTime') is not None:
            self.updated_time = m.get('UpdatedTime')

        return self

