# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeTaskResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        content: str = None,
        created_time: int = None,
        message: str = None,
        name: str = None,
        progress: int = None,
        request_id: str = None,
        status_code: str = None,
        success: bool = None,
        task_id: str = None,
        updated_time: int = None,
    ):
        # The return code.
        self.code = code
        # The task content.
        self.content = content
        # The creation time.
        self.created_time = created_time
        # The error message.
        self.message = message
        # The task name.
        self.name = name
        # The task progress percentage.
        self.progress = progress
        # The request ID.
        self.request_id = request_id
        # The task status.
        self.status_code = status_code
        # Indicates whether the request is successful.
        self.success = success
        # The task ID.
        self.task_id = task_id
        # The last modification time.
        self.updated_time = updated_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.content is not None:
            result['Content'] = self.content

        if self.created_time is not None:
            result['CreatedTime'] = self.created_time

        if self.message is not None:
            result['Message'] = self.message

        if self.name is not None:
            result['Name'] = self.name

        if self.progress is not None:
            result['Progress'] = self.progress

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.status_code is not None:
            result['StatusCode'] = self.status_code

        if self.success is not None:
            result['Success'] = self.success

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.updated_time is not None:
            result['UpdatedTime'] = self.updated_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Content') is not None:
            self.content = m.get('Content')

        if m.get('CreatedTime') is not None:
            self.created_time = m.get('CreatedTime')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Progress') is not None:
            self.progress = m.get('Progress')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('StatusCode') is not None:
            self.status_code = m.get('StatusCode')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('UpdatedTime') is not None:
            self.updated_time = m.get('UpdatedTime')

        return self

