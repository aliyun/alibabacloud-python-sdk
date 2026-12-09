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
        # The source event time in UTC RFC3339 format with second precision. Aggregation buckets use the time of the last valid source point, which does not indicate when the extreme value occurred.
        self.gmt_time = gmt_time
        # The number of valid source points after deduplication and the exclusion of non-finite values. The value is a positive integer. This field is returned only for aggregation buckets.
        self.sample_count = sample_count
        # The minimum step of valid points within the bucket, inclusive. This field is returned only for aggregation buckets.
        self.start_step = start_step
        # The non-negative framework step, where 0 is valid. Aggregation buckets use the step of the last valid source point.
        self.step = step
        # The raw finite value or bucket aggregation result. Non-finite points are omitted, and missing intervals are not padded with points or filled with zeros.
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

