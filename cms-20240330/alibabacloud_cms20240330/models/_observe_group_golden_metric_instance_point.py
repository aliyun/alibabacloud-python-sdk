# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ObserveGroupGoldenMetricInstancePoint(DaraModel):
    def __init__(
        self,
        time: int = None,
        value: float = None,
    ):
        # 样本 Unix 时间戳，单位为秒。
        self.time = time
        # 指标样本值。
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.time is not None:
            result['time'] = self.time

        if self.value is not None:
            result['value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('time') is not None:
            self.time = m.get('time')

        if m.get('value') is not None:
            self.value = m.get('value')

        return self

