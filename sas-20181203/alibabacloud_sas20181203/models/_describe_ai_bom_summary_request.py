# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeAiBomSummaryRequest(DaraModel):
    def __init__(
        self,
        biz_type: str = None,
        end_time: int = None,
        extend: str = None,
        lang: str = None,
        start_time: int = None,
    ):
        # The business type. Valid values:
        # - **ai_bom**: AI-BOM.
        # - **ai_bom_risk**: AI asset risk trend.
        # - **secret_key**: Secret key asset.
        # - **exposure**: Exposed asset. The match is case-insensitive. Invalid values are processed as **ai_bom**.
        # 
        # This parameter is required.
        self.biz_type = biz_type
        # The end time of the query. The value is a UNIX timestamp in milliseconds. This parameter is required when BizType is set to **ai_bom_risk**. The time range between StartTime and this parameter must not exceed 20 data points per day, and you can query data for up to the last 8 days.
        self.end_time = end_time
        # The extended parameter. This parameter is required when BizType is set to **secret_key**.
        self.extend = extend
        # The language of the request and response. Default value: **zh**. Valid values:
        # - **zh**: Chinese.
        # - **en**: English.
        self.lang = lang
        # The start time of the query. The value is a UNIX timestamp in milliseconds. This parameter is required when BizType is set to **ai_bom_risk**.
        self.start_time = start_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_type is not None:
            result['BizType'] = self.biz_type

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.extend is not None:
            result['Extend'] = self.extend

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizType') is not None:
            self.biz_type = m.get('BizType')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('Extend') is not None:
            self.extend = m.get('Extend')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        return self

