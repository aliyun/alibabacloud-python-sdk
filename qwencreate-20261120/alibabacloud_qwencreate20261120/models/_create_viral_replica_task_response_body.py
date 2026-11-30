# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_qwencreate20261120 import models as main_models
from darabonba.model import DaraModel

class CreateViralReplicaTaskResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.CreateViralReplicaTaskResponseBodyData = None,
        message: str = None,
        request_id: str = None,
    ):
        # The result code of the request processing. OK indicates that the call is successful, and the task progress is subject to data.taskStatus. If the call fails, the corresponding error code is returned.
        self.code = code
        # The information about the viral video replication task created in this call, including the task ID and current status. If the task has failed, this object may also contain the task error details. The value is null if the call fails.
        self.data = data
        # The result description of the API call. The value is SUCCESS if the call is successful, or the cause of the failure if the call fails.
        self.message = message
        # The request ID of the API call. Provide this value when you troubleshoot call issues. To query the task progress, use data.taskId.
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
            temp_model = main_models.CreateViralReplicaTaskResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class CreateViralReplicaTaskResponseBodyData(DaraModel):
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
        # The task-level error code. This parameter is returned when an error occurs during task processing and an error code is available. You can use this parameter together with message in the same object for troubleshooting.
        self.code = code
        # The task end time in ISO 8601 format with the UTC+8 time zone offset. This parameter is omitted if the task has not ended.
        self.end_time = end_time
        # The task-level error description. This parameter is returned when error details are available to explain the cause of the replication task failure.
        self.message = message
        # The task submission time in ISO 8601 format with the UTC+8 time zone offset, such as 2026-11-19T00:00:00+08:00.
        self.submit_time = submit_time
        # The task ID. When you call GetGenerationTask, pass this value as taskId to query the task progress and generation results.
        self.task_id = task_id
        # The task status. PENDING indicates that the task is waiting to be processed. RUNNING indicates that the task is being processed. SUCCEEDED indicates that the task is successful. FAILED indicates that the task failed. CANCELED indicates that the task is canceled.
        self.task_status = task_status
        # The task type. For a viral video replication task created by this operation, the value is VIRAL_REPLICA.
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

