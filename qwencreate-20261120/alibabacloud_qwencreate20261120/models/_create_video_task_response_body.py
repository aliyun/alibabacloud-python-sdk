# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_qwencreate20261120 import models as main_models
from darabonba.model import DaraModel

class CreateVideoTaskResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.CreateVideoTaskResponseBodyData = None,
        message: str = None,
        request_id: str = None,
    ):
        # The result code of the request processing. `OK` indicates that the call is successful, and the task progress is subject to data.taskStatus. If the call fails, the corresponding error code is returned.
        self.code = code
        # The video generation task information, including the task ID, task type, current status, and submission time. The value is `null` if the call fails.
        self.data = data
        # The result description of the API call. The value is `SUCCESS` if the call is successful, or the cause of failure if the call fails.
        self.message = message
        # The request ID of the API call. Provide this value when troubleshooting call issues. To query the task progress, use data.taskId.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('data') is not None:
            temp_model = main_models.CreateVideoTaskResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class CreateVideoTaskResponseBodyData(DaraModel):
    def __init__(
        self,
        code: str = None,
        end_time: str = None,
        message: str = None,
        submit_time: str = None,
        task_id: str = None,
        task_status: str = None,
        task_type: str = None,
    ):
        # The error code when the task execution fails, which is used to locate the cause of the task failure. The top-level code indicates the result of the API call. For the task status, see data.taskStatus.
        self.code = code
        # The task end time in ISO 8601 format with the time zone offset, such as `2026-11-20T20:01:00+08:00`. This parameter can be empty if the task has not ended.
        self.end_time = end_time
        # The cause description when the task execution fails. You can use this parameter together with data.code for troubleshooting. The top-level message describes the result of the API call.
        self.message = message
        # The task submission time in ISO 8601 format with the UTC+8 time zone offset, such as `2026-11-19T00:00:00+08:00`.
        self.submit_time = submit_time
        # The task ID. When calling GetGenerationTask, pass this value as taskId to query the task progress and generation results.
        self.task_id = task_id
        # The task status. Valid values: `PENDING` for waiting to be processed, `RUNNING` for processing, `SUCCEEDED` for success, `FAILED` for failure, and `CANCELED` for canceled.
        self.task_status = task_status
        # The task type. For video generation tasks created by this operation, the value is `VIDEO_GENERATION`.
        self.task_type = task_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.end_time is not None:
            result['endTime'] = self.end_time

        if self.message is not None:
            result['message'] = self.message

        if self.submit_time is not None:
            result['submitTime'] = self.submit_time

        if self.task_id is not None:
            result['taskId'] = self.task_id

        if self.task_status is not None:
            result['taskStatus'] = self.task_status

        if self.task_type is not None:
            result['taskType'] = self.task_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('submitTime') is not None:
            self.submit_time = m.get('submitTime')

        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')

        if m.get('taskStatus') is not None:
            self.task_status = m.get('taskStatus')

        if m.get('taskType') is not None:
            self.task_type = m.get('taskType')

        return self

