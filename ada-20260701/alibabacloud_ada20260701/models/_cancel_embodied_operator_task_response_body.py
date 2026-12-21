# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CancelEmbodiedOperatorTaskResponseBody(DaraModel):
    def __init__(
        self,
        cancel_requested: bool = None,
        request_id: str = None,
        state: str = None,
        success: bool = None,
        task_id: str = None,
    ):
        # Indicates whether the cancellation request is accepted. A value of `true` does not mean that the remote execution has stopped.
        # 
        # This parameter is required.
        self.cancel_requested = cancel_requested
        # The request ID, used for Tracing Analysis and troubleshooting.
        # 
        # This parameter is required.
        self.request_id = request_id
        # The current execution status of the task. Valid values: `accepted`, `submitting`, `queued`, `running`, `cancelling`, `succeeded`, `failed`, `cancelled`, and `unknown`.
        # 
        # This parameter is required.
        self.state = state
        # Indicates whether the operation is successful. A successful response returns `true`, which only indicates that the cancellation request is accepted. If the operation fails, an error response is returned.
        # 
        # This parameter is required.
        self.success = success
        # The unique identifier of the task. The format is `opt_` followed by 32 lowercase hexadecimal characters.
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
        if self.cancel_requested is not None:
            result['CancelRequested'] = self.cancel_requested

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.state is not None:
            result['State'] = self.state

        if self.success is not None:
            result['Success'] = self.success

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CancelRequested') is not None:
            self.cancel_requested = m.get('CancelRequested')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('State') is not None:
            self.state = m.get('State')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        return self

