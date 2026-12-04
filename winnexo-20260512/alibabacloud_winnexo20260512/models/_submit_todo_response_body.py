# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitTodoResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        completed_at: str = None,
        completed_by_user_id: str = None,
        message: str = None,
        request_id: str = None,
        status: str = None,
        todo_id: str = None,
    ):
        # The array of answer values.
        self.code = code
        # The completion time in ISO 8601 UTC format. This format differs from other fields that use UTC+8 formatting.
        self.completed_at = completed_at
        # The user ID of the user who completed the task.
        self.completed_by_user_id = completed_by_user_id
        # The error description.
        self.message = message
        # The request tracking ID.
        self.request_id = request_id
        # The status after submission. The value is always COMPLETED.
        self.status = status
        # The answer array. The original text of the question must align with the to-do task question.
        self.todo_id = todo_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.completed_at is not None:
            result['completedAt'] = self.completed_at

        if self.completed_by_user_id is not None:
            result['completedByUserId'] = self.completed_by_user_id

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.status is not None:
            result['status'] = self.status

        if self.todo_id is not None:
            result['todoId'] = self.todo_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('completedAt') is not None:
            self.completed_at = m.get('completedAt')

        if m.get('completedByUserId') is not None:
            self.completed_by_user_id = m.get('completedByUserId')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('todoId') is not None:
            self.todo_id = m.get('todoId')

        return self

