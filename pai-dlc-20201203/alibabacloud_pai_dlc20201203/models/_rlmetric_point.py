# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RLMetricPoint(DaraModel):
    def __init__(
        self,
        gmt_time: str = None,
        sample_count: int = None,
        start_step: int = None,
        step: int = None,
        value: float = None,
    ):
        # UTC RFC3339，秒精度；聚合桶使用最后一个有效源点的时间，不表示极值发生时间
        self.gmt_time = gmt_time
        # 去重且排除非有限值后的有效源点数，正整数；仅聚合桶返回
        self.sample_count = sample_count
        # 桶内有效点的最小步数，包含；仅聚合桶返回
        self.start_step = start_step
        # 非负框架步数，0 有效；聚合桶使用最后一个有效源点的步数
        self.step = step
        # 原始有限数值或桶聚合结果。非有限点省略；缺失区间不补点或填 0
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.gmt_time is not None:
            result['GmtTime'] = self.gmt_time

        if self.sample_count is not None:
            result['SampleCount'] = self.sample_count

        if self.start_step is not None:
            result['StartStep'] = self.start_step

        if self.step is not None:
            result['Step'] = self.step

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GmtTime') is not None:
            self.gmt_time = m.get('GmtTime')

        if m.get('SampleCount') is not None:
            self.sample_count = m.get('SampleCount')

        if m.get('StartStep') is not None:
            self.start_step = m.get('StartStep')

        if m.get('Step') is not None:
            self.step = m.get('Step')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

