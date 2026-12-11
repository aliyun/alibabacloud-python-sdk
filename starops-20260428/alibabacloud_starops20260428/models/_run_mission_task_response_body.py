# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RunMissionTaskResponseBody(DaraModel):
    def __init__(
        self,
        digital_employee_name: str = None,
        request_id: str = None,
        task_id: str = None,
        thread_id: str = None,
    ):
        # The name of the digital employee that executes the Mission task.
        self.digital_employee_name = digital_employee_name
        # The request ID.
        self.request_id = request_id
        # The ID of the task created by this run.
        self.task_id = task_id
        # The ID of the session created by this run.
        self.thread_id = thread_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.digital_employee_name is not None:
            result['digitalEmployeeName'] = self.digital_employee_name

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.task_id is not None:
            result['taskId'] = self.task_id

        if self.thread_id is not None:
            result['threadId'] = self.thread_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('digitalEmployeeName') is not None:
            self.digital_employee_name = m.get('digitalEmployeeName')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')

        if m.get('threadId') is not None:
            self.thread_id = m.get('threadId')

        return self

