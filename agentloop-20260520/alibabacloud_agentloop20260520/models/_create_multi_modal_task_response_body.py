# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateMultiModalTaskResponseBody(DaraModel):
    def __init__(
        self,
        msg: str = None,
        score: float = None,
        task_id: str = None,
        task_name: str = None,
    ):
        # The evaluation message. It is the description returned by the backend upon success, or the customer-visible error message upon failure.
        self.msg = msg
        # The score, ranging from 0 to 1. It is null when the evaluation fails. If the backend returns a percentage score greater than 1, it is converted to score/100 and rounded to a maximum of 4 decimal places.
        self.score = score
        # The task ID, in the format of eval-task-<32hex>. It can be used for tracing in the console or query API. It is null if the failure occurs before the task is created.
        self.task_id = task_id
        # The task name used for this call. It is also returned upon failure if the request body has been parsed.
        self.task_name = task_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.msg is not None:
            result['msg'] = self.msg

        if self.score is not None:
            result['score'] = self.score

        if self.task_id is not None:
            result['taskId'] = self.task_id

        if self.task_name is not None:
            result['taskName'] = self.task_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('msg') is not None:
            self.msg = m.get('msg')

        if m.get('score') is not None:
            self.score = m.get('score')

        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')

        if m.get('taskName') is not None:
            self.task_name = m.get('taskName')

        return self

