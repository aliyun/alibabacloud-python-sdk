# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RemoveProtectionEntitiesFromGroupResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
        task_id: str = None,
        task_type: str = None,
    ):
        # The return code. The value is 200 if the call is successful, or a numeric string representing the error code if the call fails.
        self.code = code
        # The return message. The value is successful if the call is successful, or the error description if the call fails.
        self.message = message
        # The request ID. This ID is generated and passed through by the POP gateway for troubleshooting.
        self.request_id = request_id
        # Indicates whether the call is successful. If the value is false, the gateway maps the response to an API error based on the Code and Message parameters.
        self.success = success
        # The ID of the asynchronous task created by this operation. Removing protected instances is an asynchronous process. You can call the DescribeDrTasks operation to query the task execution progress.
        self.task_id = task_id
        # The task type. The value is consistent with the asynchronous task created by this operation. Examples: BatchRemoveInstancesFromEbsGroupTask (asynchronous cloud disk replication) and BatchRemoveInstancesFromCdrGroupTask (continuous replication).
        self.task_type = task_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.task_type is not None:
            result['TaskType'] = self.task_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('TaskType') is not None:
            self.task_type = m.get('TaskType')

        return self

