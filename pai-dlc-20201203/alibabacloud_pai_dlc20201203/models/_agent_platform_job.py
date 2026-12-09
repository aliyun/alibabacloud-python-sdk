# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_pai_dlc20201203 import models as main_models
from darabonba.model import DaraModel

class AgentPlatformJob(DaraModel):
    def __init__(
        self,
        agent_job_id: str = None,
        attempt: int = None,
        created_at: str = None,
        duration_ms: int = None,
        finished_at: str = None,
        instance_id: str = None,
        job_id: str = None,
        sandbox_id: str = None,
        sandbox_info: main_models.AgentSandboxInfo = None,
        status: str = None,
        tags: List[str] = None,
        template: str = None,
    ):
        # The AP task ID.
        self.agent_job_id = agent_job_id
        # The current task attempt number.
        self.attempt = attempt
        # The creation time in UTC RFC3339 format.
        self.created_at = created_at
        # The execution duration of the current attempt in milliseconds. This value is returned only when the task is in a terminal state and both the completion time and duration are valid. Otherwise, the value is null.
        self.duration_ms = duration_ms
        # The completion time in UTC RFC3339 format. Null if the task is not in a terminal state or the completion time is invalid.
        self.finished_at = finished_at
        # The AP task instance ID.
        self.instance_id = instance_id
        # The ID of the DLC job to which the task belongs.
        self.job_id = job_id
        # The sandbox ID of the current attempt. Null if no matching information is available.
        self.sandbox_id = sandbox_id
        # The sandbox resource summary of the current attempt. Null if no matching information is available.
        self.sandbox_info = sandbox_info
        # The AP task status.
        self.status = status
        # The AP task labels, returned in their original content and order. If missing, null, or an empty array, an empty array [] is returned.
        self.tags = tags
        # The AP template name.
        self.template = template

    def validate(self):
        if self.sandbox_info:
            self.sandbox_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_job_id is not None:
            result['AgentJobId'] = self.agent_job_id

        if self.attempt is not None:
            result['Attempt'] = self.attempt

        if self.created_at is not None:
            result['CreatedAt'] = self.created_at

        if self.duration_ms is not None:
            result['DurationMs'] = self.duration_ms

        if self.finished_at is not None:
            result['FinishedAt'] = self.finished_at

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.sandbox_id is not None:
            result['SandboxId'] = self.sandbox_id

        if self.sandbox_info is not None:
            result['SandboxInfo'] = self.sandbox_info.to_map()

        if self.status is not None:
            result['Status'] = self.status

        if self.tags is not None:
            result['Tags'] = self.tags

        if self.template is not None:
            result['Template'] = self.template

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AgentJobId') is not None:
            self.agent_job_id = m.get('AgentJobId')

        if m.get('Attempt') is not None:
            self.attempt = m.get('Attempt')

        if m.get('CreatedAt') is not None:
            self.created_at = m.get('CreatedAt')

        if m.get('DurationMs') is not None:
            self.duration_ms = m.get('DurationMs')

        if m.get('FinishedAt') is not None:
            self.finished_at = m.get('FinishedAt')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('SandboxId') is not None:
            self.sandbox_id = m.get('SandboxId')

        if m.get('SandboxInfo') is not None:
            temp_model = main_models.AgentSandboxInfo()
            self.sandbox_info = temp_model.from_map(m.get('SandboxInfo'))

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Tags') is not None:
            self.tags = m.get('Tags')

        if m.get('Template') is not None:
            self.template = m.get('Template')

        return self

