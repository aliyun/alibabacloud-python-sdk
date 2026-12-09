# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_pai_dlc20201203 import models as main_models
from darabonba.model import DaraModel

class RLMetricSeries(DaraModel):
    def __init__(
        self,
        aggregation: str = None,
        downsampled: bool = None,
        metric_name: str = None,
        points: List[main_models.RLMetricPoint] = None,
    ):
        # The effective aggregation policy, returned even if no downsampling is applied.
        self.aggregation = aggregation
        # Specifies whether equal-width step bucketing is applied to meet the maximum number of points.
        self.downsampled = downsampled
        # The exact metric key for the current query.
        self.metric_name = metric_name
        # The finite data points or aggregation buckets sorted by step in ascending order. For the same step, the latest source event is used. Returns [] instead of null when no finite points are available.
        self.points = points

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
        if self.aggregation is not None:
            result['Aggregation'] = self.aggregation

        if self.downsampled is not None:
            result['Downsampled'] = self.downsampled

        if self.metric_name is not None:
            result['MetricName'] = self.metric_name

        result['Points'] = []
        if self.points is not None:
            for k1 in self.points:
                result['Points'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Aggregation') is not None:
            self.aggregation = m.get('Aggregation')

        if m.get('Downsampled') is not None:
            self.downsampled = m.get('Downsampled')

        if m.get('MetricName') is not None:
            self.metric_name = m.get('MetricName')

        self.points = []
        if m.get('Points') is not None:
            for k1 in m.get('Points'):
                temp_model = main_models.RLMetricPoint()
                self.points.append(temp_model.from_map(k1))

        return self

