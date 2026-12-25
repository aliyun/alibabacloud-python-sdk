# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class WorkspaceGroupTask(DaraModel):
    def __init__(
        self,
        attempts: int = None,
        created_at: str = None,
        error_type: str = None,
        phase: str = None,
        processed_count: int = None,
        retry_at: str = None,
        superseded_by: str = None,
        target_version: int = None,
        task_id: str = None,
        updated_at: str = None,
    ):
        # 已经认领执行的次数。
        self.attempts = attempts
        # UTC ISO 8601 时间。
        self.created_at = created_at
        # 安全的错误分类，不包含凭证或原始云端错误。
        self.error_type = error_type
        # PENDING、COMPILING、PUBLISHING、WAITING_ACTIVATION、SCANNING、VERIFYING、MEMBERSHIP_SUCCEEDED 或 SUPERSEDED；排队不表示已打标。
        self.phase = phase
        # 已保存检查点对应的处理数量；不是精确百分比。
        self.processed_count = processed_count
        # UTC ISO 8601 时间；为空表示没有安排延迟重试。
        self.retry_at = retry_at
        # 本任务被新版本替代后的任务 UUID。
        self.superseded_by = superseded_by
        # 本任务期望执行的规则版本。
        self.target_version = target_version
        # 持久化任务 UUID。
        self.task_id = task_id
        # UTC ISO 8601 时间。
        self.updated_at = updated_at

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attempts is not None:
            result['attempts'] = self.attempts

        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.error_type is not None:
            result['errorType'] = self.error_type

        if self.phase is not None:
            result['phase'] = self.phase

        if self.processed_count is not None:
            result['processedCount'] = self.processed_count

        if self.retry_at is not None:
            result['retryAt'] = self.retry_at

        if self.superseded_by is not None:
            result['supersededBy'] = self.superseded_by

        if self.target_version is not None:
            result['targetVersion'] = self.target_version

        if self.task_id is not None:
            result['taskId'] = self.task_id

        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('attempts') is not None:
            self.attempts = m.get('attempts')

        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('errorType') is not None:
            self.error_type = m.get('errorType')

        if m.get('phase') is not None:
            self.phase = m.get('phase')

        if m.get('processedCount') is not None:
            self.processed_count = m.get('processedCount')

        if m.get('retryAt') is not None:
            self.retry_at = m.get('retryAt')

        if m.get('supersededBy') is not None:
            self.superseded_by = m.get('supersededBy')

        if m.get('targetVersion') is not None:
            self.target_version = m.get('targetVersion')

        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        return self

