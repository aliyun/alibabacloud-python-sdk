# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_winnexo20260512 import models as main_models
from darabonba.model import DaraModel

class CreateSessionScanTaskResponseBody(DaraModel):
    def __init__(
        self,
        blocked_reason: str = None,
        code: str = None,
        definition_id: str = None,
        execution: main_models.CreateSessionScanTaskResponseBodyExecution = None,
        message: str = None,
        next_run_at: str = None,
        request_id: str = None,
        schedule_enabled: bool = None,
        version: int = None,
    ):
        # The identifier of the reason why the current operation cannot be performed. This field is empty when the operation is allowed.
        self.blocked_reason = blocked_reason
        # The business status code. A value of 200 indicates success. A failure returns a backend error code, such as ERR.* or InvalidParameter.*.
        self.code = code
        # The task definition ID. This ID is returned by the create or list tasks operation and is a positive integer in string format.
        self.definition_id = definition_id
        # The initial execution information returned when the task is created and run immediately.
        self.execution = execution
        # The error description. This field is empty when the operation is successful.
        self.message = message
        # The next scheduled execution time in UTC. This field is empty when the schedule is disabled.
        self.next_run_at = next_run_at
        # The request tracking ID.
        self.request_id = request_id
        # Indicates whether the schedule is enabled. Scheduled executions are not triggered when the schedule is disabled.
        self.schedule_enabled = schedule_enabled
        # The current task version. Pass the version number returned by the most recent query when you update the task.
        self.version = version

    def validate(self):
        if self.execution:
            self.execution.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.blocked_reason is not None:
            result['blockedReason'] = self.blocked_reason

        if self.code is not None:
            result['code'] = self.code

        if self.definition_id is not None:
            result['definitionId'] = self.definition_id

        if self.execution is not None:
            result['execution'] = self.execution.to_map()

        if self.message is not None:
            result['message'] = self.message

        if self.next_run_at is not None:
            result['nextRunAt'] = self.next_run_at

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.schedule_enabled is not None:
            result['scheduleEnabled'] = self.schedule_enabled

        if self.version is not None:
            result['version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('blockedReason') is not None:
            self.blocked_reason = m.get('blockedReason')

        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('definitionId') is not None:
            self.definition_id = m.get('definitionId')

        if m.get('execution') is not None:
            temp_model = main_models.CreateSessionScanTaskResponseBodyExecution()
            self.execution = temp_model.from_map(m.get('execution'))

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('nextRunAt') is not None:
            self.next_run_at = m.get('nextRunAt')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('scheduleEnabled') is not None:
            self.schedule_enabled = m.get('scheduleEnabled')

        if m.get('version') is not None:
            self.version = m.get('version')

        return self

class CreateSessionScanTaskResponseBodyExecution(DaraModel):
    def __init__(
        self,
        dispatch_status: str = None,
        status: str = None,
        task_key: str = None,
    ):
        # The scheduling and delivery status. This status changes asynchronously after the request is accepted.
        self.dispatch_status = dispatch_status
        # The scan status. Valid values:
        # - QUEUED: The scan is queued.
        # - RUNNING: The scan is running.
        # - SUCCESS: The scan is successful.
        # - FAILED: The scan failed.
        # - CANCELLED: The scan is canceled.
        self.status = status
        # The execution ID of a scan. This ID is returned by the run operation or the execution record list.
        self.task_key = task_key

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dispatch_status is not None:
            result['dispatchStatus'] = self.dispatch_status

        if self.status is not None:
            result['status'] = self.status

        if self.task_key is not None:
            result['taskKey'] = self.task_key

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('dispatchStatus') is not None:
            self.dispatch_status = m.get('dispatchStatus')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('taskKey') is not None:
            self.task_key = m.get('taskKey')

        return self

