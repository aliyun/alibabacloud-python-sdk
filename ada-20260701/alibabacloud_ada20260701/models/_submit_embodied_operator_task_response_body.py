# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitEmbodiedOperatorTaskResponseBody(DaraModel):
    def __init__(
        self,
        created_at: int = None,
        operator_id: str = None,
        request_id: str = None,
        resolved_version: str = None,
        state: str = None,
        success: bool = None,
        task_id: str = None,
    ):
        # The acceptance time of the task. The value is a UNIX timestamp in milliseconds.
        # 
        # This parameter is required.
        self.created_at = created_at
        # The unique identifier of the operator used by the task.
        # 
        # This parameter is required.
        self.operator_id = operator_id
        # The request ID, which is used for Tracing Analysis and troubleshooting.
        # 
        # This parameter is required.
        self.request_id = request_id
        # The operator version fixed upon acceptance.
        # 
        # This parameter is required.
        self.resolved_version = resolved_version
        # The current execution status of the task. Valid values: `accepted`, `submitting`, `queued`, `running`, `cancelling`, `succeeded`, `failed`, `cancelled`, and `unknown`.
        # 
        # This parameter is required.
        self.state = state
        # Indicates whether the operation is successful. A success response returns `true`, which only indicates successful acceptance and does not mean that remote execution is complete. An error response is returned upon failure.
        # 
        # This parameter is required.
        self.success = success
        # The unique identifier of the created task. The format is `opt_` followed by 32 lowercase hexadecimal characters.
        # 
        # This parameter is required.
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.created_at is not None:
            result['CreatedAt'] = self.created_at

        if self.operator_id is not None:
            result['OperatorId'] = self.operator_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.resolved_version is not None:
            result['ResolvedVersion'] = self.resolved_version

        if self.state is not None:
            result['State'] = self.state

        if self.success is not None:
            result['Success'] = self.success

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreatedAt') is not None:
            self.created_at = m.get('CreatedAt')

        if m.get('OperatorId') is not None:
            self.operator_id = m.get('OperatorId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('ResolvedVersion') is not None:
            self.resolved_version = m.get('ResolvedVersion')

        if m.get('State') is not None:
            self.state = m.get('State')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        return self

