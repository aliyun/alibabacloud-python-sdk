# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class AlertTargetConflictFieldRow(DaraModel):
    def __init__(
        self,
        different: bool = None,
        field_ref: str = None,
        label: str = None,
        left: main_models.AlertTargetConflictFieldValue = None,
        path_segments: List[str] = None,
        right: main_models.AlertTargetConflictFieldValue = None,
    ):
        # 按检测时的真实内容比较；旧结果即使两侧遮罩值相同，本字段仍可能为 true。
        self.different = different
        # 用于定位保存字段行的不透明引用；与 pathSegments 中的字段路径原文分开，不是业务值。
        self.field_ref = field_ref
        # 检测时保存的字段标签；新检测不脱敏，供纯文本渲染。
        self.label = label
        # 保存的左侧候选字段存在性、显示值和历史兼容遮罩标志；新检测保留原值及类型，masked 固定为 false。
        self.left = left
        # 检测时保存的字段路径段，包含静态字段名与动态键原文；新检测不脱敏，不替换为安全别名。
        self.path_segments = path_segments
        # 保存的右侧候选字段存在性、显示值和历史兼容遮罩标志；新检测保留原值及类型，masked 固定为 false。
        self.right = right

    def validate(self):
        if self.left:
            self.left.validate()
        if self.right:
            self.right.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.different is not None:
            result['different'] = self.different

        if self.field_ref is not None:
            result['fieldRef'] = self.field_ref

        if self.label is not None:
            result['label'] = self.label

        if self.left is not None:
            result['left'] = self.left.to_map()

        if self.path_segments is not None:
            result['pathSegments'] = self.path_segments

        if self.right is not None:
            result['right'] = self.right.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('different') is not None:
            self.different = m.get('different')

        if m.get('fieldRef') is not None:
            self.field_ref = m.get('fieldRef')

        if m.get('label') is not None:
            self.label = m.get('label')

        if m.get('left') is not None:
            temp_model = main_models.AlertTargetConflictFieldValue()
            self.left = temp_model.from_map(m.get('left'))

        if m.get('pathSegments') is not None:
            self.path_segments = m.get('pathSegments')

        if m.get('right') is not None:
            temp_model = main_models.AlertTargetConflictFieldValue()
            self.right = temp_model.from_map(m.get('right'))

        return self

