# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class WorkspaceGroupMetricSchedule(DaraModel):
    def __init__(
        self,
        attempts: int = None,
        desired_version: int = None,
        error_type: str = None,
        last_round_finished_at: str = None,
        next_due_at: str = None,
        processed_count: int = None,
        round_version: int = None,
        updated_at: str = None,
    ):
        # 当前轮次的认领次数。
        self.attempts = attempts
        # 最近一次指标配置或成员完成通知版本。
        self.desired_version = desired_version
        # 安全的错误分类，不含原始异常。
        self.error_type = error_type
        # UTC ISO 8601 时间；不代表目标发送成功。
        self.last_round_finished_at = last_round_finished_at
        # UTC ISO 8601 时间；为空表示未安排周期执行。
        self.next_due_at = next_due_at
        # 已保存的处理计数，不是精确进度百分比。
        self.processed_count = processed_count
        # 当前调度轮次消费的通知版本。
        self.round_version = round_version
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

        if self.desired_version is not None:
            result['desiredVersion'] = self.desired_version

        if self.error_type is not None:
            result['errorType'] = self.error_type

        if self.last_round_finished_at is not None:
            result['lastRoundFinishedAt'] = self.last_round_finished_at

        if self.next_due_at is not None:
            result['nextDueAt'] = self.next_due_at

        if self.processed_count is not None:
            result['processedCount'] = self.processed_count

        if self.round_version is not None:
            result['roundVersion'] = self.round_version

        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('attempts') is not None:
            self.attempts = m.get('attempts')

        if m.get('desiredVersion') is not None:
            self.desired_version = m.get('desiredVersion')

        if m.get('errorType') is not None:
            self.error_type = m.get('errorType')

        if m.get('lastRoundFinishedAt') is not None:
            self.last_round_finished_at = m.get('lastRoundFinishedAt')

        if m.get('nextDueAt') is not None:
            self.next_due_at = m.get('nextDueAt')

        if m.get('processedCount') is not None:
            self.processed_count = m.get('processedCount')

        if m.get('roundVersion') is not None:
            self.round_version = m.get('roundVersion')

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        return self

