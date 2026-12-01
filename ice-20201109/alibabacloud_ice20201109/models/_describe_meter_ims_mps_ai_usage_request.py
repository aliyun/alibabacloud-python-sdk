# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeMeterImsMpsAiUsageRequest(DaraModel):
    def __init__(
        self,
        end_ts: int = None,
        interval: int = None,
        region: str = None,
        start_ts: int = None,
    ):
        # The end timestamp, which is a 10-digit UNIX timestamp. The maximum query interval is 31 days, which means the interval between this parameter and StartTs cannot exceed 31 days.
        # 
        # This parameter is required.
        self.end_ts = end_ts
        # The time granularity. Valid values:
        # - 3600: hourly granularity.
        # - 86400: daily granularity.
        # 
        # This parameter is required.
        self.interval = interval
        # The region. This parameter does not take effect. By default, the usage across all regions is returned.
        self.region = region
        # The start timestamp, which is a 10-digit UNIX timestamp. Data from up to 90 days ago can be queried.
        # 
        # This parameter is required.
        self.start_ts = start_ts

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_ts is not None:
            result['EndTs'] = self.end_ts

        if self.interval is not None:
            result['Interval'] = self.interval

        if self.region is not None:
            result['Region'] = self.region

        if self.start_ts is not None:
            result['StartTs'] = self.start_ts

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndTs') is not None:
            self.end_ts = m.get('EndTs')

        if m.get('Interval') is not None:
            self.interval = m.get('Interval')

        if m.get('Region') is not None:
            self.region = m.get('Region')

        if m.get('StartTs') is not None:
            self.start_ts = m.get('StartTs')

        return self

