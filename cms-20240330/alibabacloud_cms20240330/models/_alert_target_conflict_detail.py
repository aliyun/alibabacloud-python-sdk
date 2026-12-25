# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class AlertTargetConflictDetail(DaraModel):
    def __init__(
        self,
        candidates: List[main_models.AlertTargetConflictCandidate] = None,
        conflict_kinds: List[str] = None,
        conflict_sources: List[str] = None,
        difference_fields: List[str] = None,
        field_rows: List[main_models.AlertTargetConflictFieldRow] = None,
        object_key: str = None,
        object_type: str = None,
        observed_at: str = None,
        pairs: List[main_models.AlertTargetConflictPair] = None,
        prediction: main_models.AlertTargetConflictPrediction = None,
        view: str = None,
    ):
        # 所有检测时保存的候选；新检测的业务标识与名称原样返回，不脱敏，保留同源多值与原点。
        self.candidates = candidates
        # 来源间、来源与目标、同源候选差异的非互斥标签。
        self.conflict_kinds = conflict_kinds
        # 参与冲突的 CMS、ARMS、OBS 来源标签。
        self.conflict_sources = conflict_sources
        # 检测时保存的差异字段名或路径；新检测保留动态键原文，不脱敏。
        self.difference_fields = difference_fields
        # 本次详情页的字段行；新检测的字段值与路径不脱敏，保留原值及类型；页大小及游标在响应顶层 MaxResults、NextToken，TotalCount 是所选比较对和视图的字段行总数。
        self.field_rows = field_rows
        # 当前成功结果中的稳定不透明目标身份键。
        self.object_key = object_key
        # CONTACT、CONTACT_GROUP、ALERT_ROBOT 或 WEBHOOK。
        self.object_type = object_type
        # ISO 8601 格式，包含时区；本身份最后完整观察时间，不是当前配置时间。
        self.observed_at = observed_at
        # 通过 Pair 或左右 CandidateRef 选择已保存比较对，不能选择其他对象或版本中的引用。
        self.pairs = pairs
        # 检测阶段保存的预判，不在详情查询时重新计算。
        self.prediction = prediction
        # DIFFERENCES 仅差异字段；COMPARED_FIELDS 全部比较白名单字段；新检测不屏蔽这些字段中的业务值，不新增或支持 RAW 视图。
        self.view = view

    def validate(self):
        if self.candidates:
            for v1 in self.candidates:
                 if v1:
                    v1.validate()
        if self.field_rows:
            for v1 in self.field_rows:
                 if v1:
                    v1.validate()
        if self.pairs:
            for v1 in self.pairs:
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

        result['fieldRows'] = []
        if self.field_rows is not None:
            for k1 in self.field_rows:
                result['fieldRows'].append(k1.to_map() if k1 else None)

        if self.object_key is not None:
            result['objectKey'] = self.object_key

        if self.object_type is not None:
            result['objectType'] = self.object_type

        if self.observed_at is not None:
            result['observedAt'] = self.observed_at

        result['pairs'] = []
        if self.pairs is not None:
            for k1 in self.pairs:
                result['pairs'].append(k1.to_map() if k1 else None)

        if self.prediction is not None:
            result['prediction'] = self.prediction.to_map()

        if self.view is not None:
            result['view'] = self.view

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

        self.field_rows = []
        if m.get('fieldRows') is not None:
            for k1 in m.get('fieldRows'):
                temp_model = main_models.AlertTargetConflictFieldRow()
                self.field_rows.append(temp_model.from_map(k1))

        if m.get('objectKey') is not None:
            self.object_key = m.get('objectKey')

        if m.get('objectType') is not None:
            self.object_type = m.get('objectType')

        if m.get('observedAt') is not None:
            self.observed_at = m.get('observedAt')

        self.pairs = []
        if m.get('pairs') is not None:
            for k1 in m.get('pairs'):
                temp_model = main_models.AlertTargetConflictPair()
                self.pairs.append(temp_model.from_map(k1))

        if m.get('prediction') is not None:
            temp_model = main_models.AlertTargetConflictPrediction()
            self.prediction = temp_model.from_map(m.get('prediction'))

        if m.get('view') is not None:
            self.view = m.get('view')

        return self

