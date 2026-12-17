# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ConversionDataRequest(DaraModel):
    def __init__(
        self,
        conversion_rate: str = None,
        report_time: int = None,
    ):
        # The reported value for conversion rate monitoring.
        # > The value must be of the double type and fall within the range of [0, 1].
        # 
        # This parameter is required.
        self.conversion_rate = conversion_rate
        # The time when the conversion rate is observed. The value must be a UNIX timestamp in milliseconds.
        # 
        # > If this parameter is not specified, the current timestamp is used by default.
        self.report_time = report_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.conversion_rate is not None:
            result['ConversionRate'] = self.conversion_rate

        if self.report_time is not None:
            result['ReportTime'] = self.report_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConversionRate') is not None:
            self.conversion_rate = m.get('ConversionRate')

        if m.get('ReportTime') is not None:
            self.report_time = m.get('ReportTime')

        return self

