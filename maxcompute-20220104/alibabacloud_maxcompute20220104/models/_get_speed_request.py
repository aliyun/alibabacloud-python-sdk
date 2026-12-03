# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetSpeedRequest(DaraModel):
    def __init__(
        self,
        end: str = None,
        interval: str = None,
        start: str = None,
    ):
        # The end time for statistics collection. If interval is set to DAY, statistics are collected by date, and the first 10 characters of the value must be in the yyyy-MM-dd format. If interval is set to HOUR, the value must be in the yyyy-MM-ddTHH:mm:ss format, with the date and time separated by the letter T.
        # 
        # This parameter is required.
        self.end = end
        # The statistical granularity. Valid values:
        # - DAY: Collects statistics by day.
        # - HOUR: Collects statistics by hour.
        # Default value: DAY. The value is case-insensitive.
        self.interval = interval
        # The start time for statistics collection. If interval is set to DAY, statistics are collected by date, and the first 10 characters of the value must be in the yyyy-MM-dd format. If interval is set to HOUR, the value must be in the yyyy-MM-ddTHH:mm:ss format, with the date and time separated by the letter T.
        # 
        # This parameter is required.
        self.start = start

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end is not None:
            result['end'] = self.end

        if self.interval is not None:
            result['interval'] = self.interval

        if self.start is not None:
            result['start'] = self.start

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('end') is not None:
            self.end = m.get('end')

        if m.get('interval') is not None:
            self.interval = m.get('interval')

        if m.get('start') is not None:
            self.start = m.get('start')

        return self

