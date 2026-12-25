# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class ObserveGroupGoldenMetricInstanceSeries(DaraModel):
    def __init__(
        self,
        key: str = None,
        points: List[main_models.ObserveGroupGoldenMetricInstancePoint] = None,
        region: str = None,
    ):
        # 实体键。
        self.key = key
        # 实例指标样本。
        self.points = points
        # 资源地域。
        self.region = region

    def validate(self):
        if self.points:
            for v1 in self.points:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['key'] = self.key

        result['points'] = []
        if self.points is not None:
            for k1 in self.points:
                result['points'].append(k1.to_map() if k1 else None)

        if self.region is not None:
            result['region'] = self.region

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('key') is not None:
            self.key = m.get('key')

        self.points = []
        if m.get('points') is not None:
            for k1 in m.get('points'):
                temp_model = main_models.ObserveGroupGoldenMetricInstancePoint()
                self.points.append(temp_model.from_map(k1))

        if m.get('region') is not None:
            self.region = m.get('region')

        return self

