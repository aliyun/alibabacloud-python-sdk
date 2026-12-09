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
        # The source event time of this scalar in UTC RFC3339 format with second precision.
        self.gmt_time = gmt_time
        # The exact and case-sensitive native metric key.
        self.metric_name = metric_name
        # The highest observed step for this metric within the effective log window, where 0 is valid. Steps for sparse metrics may vary.
        self.step = step
        # The latest observed value. Null or non-finite values are null, without falling back to earlier finite values or defaulting to 0. The status is Available for complete reads, and a null value itself does not generate a reason code. The status remains Partial when the query is restricted or the record is corrupted.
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

