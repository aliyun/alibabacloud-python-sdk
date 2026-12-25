# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class AlertTargetConflictSummary(DaraModel):
    def __init__(
        self,
        candidates: List[main_models.AlertTargetConflictCandidate] = None,
        conflict_kinds: List[str] = None,
        conflict_sources: List[str] = None,
        difference_fields: List[str] = None,
        object_key: str = None,
        object_type: str = None,
        observed_at: str = None,
        prediction: main_models.AlertTargetConflictPrediction = None,
    ):
        # 检测时保存的完整候选数组；新检测的业务标识与名称原样返回，不脱敏；同一来源允许多项，不用来源到单值的映射覆盖。
        self.candidates = candidates
        # 非互斥标签：来源间、来源与目标、同源候选差异。
        self.conflict_kinds = conflict_kinds
        # 参与冲突的 CMS、ARMS、OBS 来源标签。
        self.conflict_sources = conflict_sources
        # 检测时保存的差异字段名或路径；新检测保留动态键原文，不脱敏。
        self.difference_fields = difference_fields
        # 稳定不透明目标身份键；不是裸标识、内容 hash 或授权凭据。
        self.object_key = object_key
        # CONTACT、CONTACT_GROUP、ALERT_ROBOT 或 WEBHOOK；不包含排班。
        self.object_type = object_type
        # ISO 8601 格式，包含时区；本身份最后完整评估的观察时间。
        self.observed_at = observed_at
        # 与检测一并保存的预判；未启用时 State 为 NOT_ENABLED。
        self.prediction = prediction

    def validate(self):
        if self.candidates:
            for v1 in self.candidates:
                 if v1:
                    v1.validate()
        if self.prediction:
            self.prediction.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['candidates'] = []
        if self.candidates is not None:
            for k1 in self.candidates:
                result['candidates'].append(k1.to_map() if k1 else None)

        if self.conflict_kinds is not None:
            result['conflictKinds'] = self.conflict_kinds

        if self.conflict_sources is not None:
            result['conflictSources'] = self.conflict_sources

        if self.difference_fields is not None:
            result['differenceFields'] = self.difference_fields

        if self.object_key is not None:
            result['objectKey'] = self.object_key

        if self.object_type is not None:
            result['objectType'] = self.object_type

        if self.observed_at is not None:
            result['observedAt'] = self.observed_at

        if self.prediction is not None:
            result['prediction'] = self.prediction.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.candidates = []
        if m.get('candidates') is not None:
            for k1 in m.get('candidates'):
                temp_model = main_models.AlertTargetConflictCandidate()
                self.candidates.append(temp_model.from_map(k1))

        if m.get('conflictKinds') is not None:
            self.conflict_kinds = m.get('conflictKinds')

        if m.get('conflictSources') is not None:
            self.conflict_sources = m.get('conflictSources')

        if m.get('differenceFields') is not None:
            self.difference_fields = m.get('differenceFields')

        if m.get('objectKey') is not None:
            self.object_key = m.get('objectKey')

        if m.get('objectType') is not None:
            self.object_type = m.get('objectType')

        if m.get('observedAt') is not None:
            self.observed_at = m.get('observedAt')

        if m.get('prediction') is not None:
            temp_model = main_models.AlertTargetConflictPrediction()
            self.prediction = temp_model.from_map(m.get('prediction'))

        return self

