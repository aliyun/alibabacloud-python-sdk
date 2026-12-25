# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ObserveGroupGoldenMetricPoint(DaraModel):
    def __init__(
        self,
        covered: int = None,
        members: int = None,
        time: int = None,
        value: float = None,
    ):
        # 有样本的成员数量。
        self.covered = covered
        # 成员数量。
        self.members = members
        # 样本的 Unix 毫秒时间戳。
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
        if self.covered is not None:
            result['covered'] = self.covered

        if self.members is not None:
            result['members'] = self.members

        if self.time is not None:
            result['time'] = self.time

        if self.value is not None:
            result['value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('covered') is not None:
            self.covered = m.get('covered')

        if m.get('members') is not None:
            self.members = m.get('members')

        if m.get('time') is not None:
            self.time = m.get('time')

        if m.get('value') is not None:
            self.value = m.get('value')

        return self

