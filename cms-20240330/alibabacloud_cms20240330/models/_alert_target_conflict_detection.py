# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class AlertTargetConflictDetection(DaraModel):
    def __init__(
        self,
        completed_at: str = None,
        detection_id: str = None,
        evaluated_count: int = None,
        failure: main_models.AlertTargetConflictFailure = None,
        phase: str = None,
        processed_rows: int = None,
        queued_at: str = None,
        read_completed_at: str = None,
        read_started_at: str = None,
        started_at: str = None,
        state: str = None,
    ):
        # ISO 8601 格式，包含时区；检测成功或失败的结束时间，运行中为空。
        self.completed_at = completed_at
        # 最近一次检测的不透明标识，不是查询任意历史任务的凭据。
        self.detection_id = detection_id
        # 允许同一身份被重复评估，不等于最终去重对象数。
        self.evaluated_count = evaluated_count
        # 失败时返回安全码和通用说明；不包含 SQL、原始配置、凭证或解析 cause，其他状态可为空。
        self.failure = failure
        # READ_AND_COMPARE：读取与比较；FINALIZE：冻结结果并汇总；PUBLISH：原子发布。排队时可为空。
        self.phase = phase
        # 进度计数，不是独立对象总量，不用于计算精确百分比。
        self.processed_rows = processed_rows
        # ISO 8601 格式，包含时区；表示持久接纳时间，不表示已开始读取。
        self.queued_at = queued_at
        # ISO 8601 格式，包含时区；读取未完成时为空。
        self.read_completed_at = read_completed_at
        # ISO 8601 格式，包含时区；不是整户一致性快照时间。
        self.read_started_at = read_started_at
        # ISO 8601 格式，包含时区；尚未开始时为空。
        self.started_at = started_at
        # QUEUED：已持久接纳；RUNNING：检测中；SUCCESS：完整检测并发布成功，不表示无冲突；FAILED：检测失败，上次成功结果保持不变。
        self.state = state

    def validate(self):
        if self.failure:
            self.failure.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.completed_at is not None:
            result['completedAt'] = self.completed_at

        if self.detection_id is not None:
            result['detectionId'] = self.detection_id

        if self.evaluated_count is not None:
            result['evaluatedCount'] = self.evaluated_count

        if self.failure is not None:
            result['failure'] = self.failure.to_map()

        if self.phase is not None:
            result['phase'] = self.phase

        if self.processed_rows is not None:
            result['processedRows'] = self.processed_rows

        if self.queued_at is not None:
            result['queuedAt'] = self.queued_at

        if self.read_completed_at is not None:
            result['readCompletedAt'] = self.read_completed_at

        if self.read_started_at is not None:
            result['readStartedAt'] = self.read_started_at

        if self.started_at is not None:
            result['startedAt'] = self.started_at

        if self.state is not None:
            result['state'] = self.state

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('completedAt') is not None:
            self.completed_at = m.get('completedAt')

        if m.get('detectionId') is not None:
            self.detection_id = m.get('detectionId')

        if m.get('evaluatedCount') is not None:
            self.evaluated_count = m.get('evaluatedCount')

        if m.get('failure') is not None:
            temp_model = main_models.AlertTargetConflictFailure()
            self.failure = temp_model.from_map(m.get('failure'))

        if m.get('phase') is not None:
            self.phase = m.get('phase')

        if m.get('processedRows') is not None:
            self.processed_rows = m.get('processedRows')

        if m.get('queuedAt') is not None:
            self.queued_at = m.get('queuedAt')

        if m.get('readCompletedAt') is not None:
            self.read_completed_at = m.get('readCompletedAt')

        if m.get('readStartedAt') is not None:
            self.read_started_at = m.get('readStartedAt')

        if m.get('startedAt') is not None:
            self.started_at = m.get('startedAt')

        if m.get('state') is not None:
            self.state = m.get('state')

        return self

