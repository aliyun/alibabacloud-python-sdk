# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Any

from darabonba.model import DaraModel

class AlertTargetConflictFieldValue(DaraModel):
    def __init__(
        self,
        candidate_ref: str = None,
        display_value: Any = None,
        display_value_json: str = None,
        masked: bool = None,
        present: bool = None,
    ):
        # 该值所属候选的 CandidateRef。
        self.candidate_ref = candidate_ref
        # 兼容原值字段，按检测时类型返回；POP 出参映射可能省略 null 键。新检测优先使用 displayValueJson 恢复精确原值，不能从省略键推定 null 或空集合。旧结果可能仍为已脱敏值，需重新检测。
        self.display_value = display_value
        # 可选的原值承载字段，仅 present=true、masked=false 且原路径可精确回查的新检测值提供。内容是一个完整 JSON 值的序列化字符串：null 为字符串 null，空串为两个引号，数组和对象保持结构，数字保持精度。解码后是候选原值，不是显示文案；不得用普通浮点解析损坏高精度数值。旧结果、不可回查的子路径和派生比较视图不提供，必要时使用已保存完整根字段；字段缺失不能补空值。此字段不改变 different、字段存在性或策略结论。
        self.display_value_json = display_value_json
        # 历史兼容字段；新代码生成的检测结果不脱敏，固定为 false。旧结果可能为 true，需新代码部署后重新检测才能生成未脱敏结果；true 不表示字段缺失。
        self.masked = masked
        # false 表示字段不存在；true 表示字段存在，包括值为 null；遮罩状态由 masked 表示。
        self.present = present

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.candidate_ref is not None:
            result['candidateRef'] = self.candidate_ref

        if self.display_value is not None:
            result['displayValue'] = self.display_value

        if self.display_value_json is not None:
            result['displayValueJson'] = self.display_value_json

        if self.masked is not None:
            result['masked'] = self.masked

        if self.present is not None:
            result['present'] = self.present

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('candidateRef') is not None:
            self.candidate_ref = m.get('candidateRef')

        if m.get('displayValue') is not None:
            self.display_value = m.get('displayValue')

        if m.get('displayValueJson') is not None:
            self.display_value_json = m.get('displayValueJson')

        if m.get('masked') is not None:
            self.masked = m.get('masked')

        if m.get('present') is not None:
            self.present = m.get('present')

        return self

