# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RLMetricScalar(DaraModel):
    def __init__(
        self,
        gmt_time: str = None,
        metric_name: str = None,
        step: int = None,
        value: float = None,
    ):
        # 该标量的源事件时间，UTC RFC3339，秒精度
        self.gmt_time = gmt_time
        # 精确且区分大小写的原生指标键
        self.metric_name = metric_name
        # 该指标在生效日志窗口内最高已观测步数，0 有效；稀疏指标的步数可以不同
        self.step = step
        # 最新已观测值；空值或非有限值为 null，不回退到较早有限值，也不填 0。完整读取时为 Available，空值本身不产生原因码；查询受限或记录损坏时仍为 Partial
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

        if self.metric_name is not None:
            result['MetricName'] = self.metric_name

        if self.step is not None:
            result['Step'] = self.step

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GmtTime') is not None:
            self.gmt_time = m.get('GmtTime')

        if m.get('MetricName') is not None:
            self.metric_name = m.get('MetricName')

        if m.get('Step') is not None:
            self.step = m.get('Step')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

