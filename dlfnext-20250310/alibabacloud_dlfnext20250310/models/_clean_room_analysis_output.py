# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dlfnext20250310 import models as main_models
from darabonba.model import DaraModel

class CleanRoomAnalysisOutput(DaraModel):
    def __init__(
        self,
        max_rows: int = None,
        name: str = None,
        output_destination: main_models.CleanRoomOutputDestination = None,
    ):
        # 单次运行允许输出的最大行数，须为正整数，范围 1 至 2147483646。
        self.max_rows = max_rows
        # 逻辑输出表名，匹配 [a-z][a-z0-9_]{0,127}；运行时附加 runId 后缀直接写入空间创建者配置的目标 Paimon 库。
        self.name = name
        # 该分析版本提交时冻结的目标输出库信息（来自空间创建者的 outputDestination 配置），提交分析请求时无需填写。
        self.output_destination = output_destination

    def validate(self):
        if self.output_destination:
            self.output_destination.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_rows is not None:
            result['maxRows'] = self.max_rows

        if self.name is not None:
            result['name'] = self.name

        if self.output_destination is not None:
            result['outputDestination'] = self.output_destination.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxRows') is not None:
            self.max_rows = m.get('maxRows')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('outputDestination') is not None:
            temp_model = main_models.CleanRoomOutputDestination()
            self.output_destination = temp_model.from_map(m.get('outputDestination'))

        return self

