# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class WorkspaceGroupTaskRetry(DaraModel):
    def __init__(
        self,
        accepted: bool = None,
        retry_at: str = None,
        task_id: str = None,
    ):
        # true 表示已提前退避时间或已经到期；仍由 worker 正常认领执行。
        self.accepted = accepted
        # 数据库记录的 UTC ISO 8601 最早可重试时间。
        self.retry_at = retry_at
        # 被安排重试的当前任务 UUID。
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.accepted is not None:
            result['accepted'] = self.accepted

        if self.retry_at is not None:
            result['retryAt'] = self.retry_at

        if self.task_id is not None:
            result['taskId'] = self.task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('accepted') is not None:
            self.accepted = m.get('accepted')

        if m.get('retryAt') is not None:
            self.retry_at = m.get('retryAt')

        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')

        return self

