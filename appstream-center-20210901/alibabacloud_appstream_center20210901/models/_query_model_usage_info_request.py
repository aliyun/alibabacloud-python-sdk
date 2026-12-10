# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class QueryModelUsageInfoRequest(DaraModel):
    def __init__(
        self,
        biz_type: int = None,
        end_date: str = None,
        model_type: str = None,
        start_date: str = None,
        stat_date_type: str = None,
    ):
        # The business type. This parameter is required and has no default value. The mapping between business types and valid values is as follows:
        # 
        # - 1: Enterprise Edition.
        # - 10: Personal Edition.
        # - 20: Commercial Edition.
        # - 70: Agentic Computer.
        # 
        # **The API directly queries the model usage of the current account based on the specified BizType and does not automatically convert or replace the business type.** To query the usage of the Agentic Computer business, you must explicitly set BizType to 70. The usage of different business types is calculated separately.
        # 
        # This parameter is required.
        self.biz_type = biz_type
        # The end date of the custom query. The format is yyyy-MM-dd. The date is interpreted as a calendar day in the Asia/Shanghai (UTC+8) time zone and includes the current day. The value is a date string and does not include hours, minutes, seconds, or a time zone suffix.
        # 
        # **This parameter can be specified only when StatDateType is set to 1d, and it must be specified or omitted together with StartDate.** The end date cannot be earlier than the start date. The total number of days, including the start and end dates, cannot exceed 90. If you do not use a custom date, omit these two parameters directly. Do not pass empty strings or blank spaces.
        self.end_date = end_date
        # The model type filter. If this parameter is not specified or an empty string is passed, no filtering by type is performed. The value is case-insensitive:
        # 
        # - LLM: Large language model.
        # - IMAGE: Image model.
        # - VIDEO: Video model.
        # - AUDIO: Audio model.
        # - EMBEDDING: Embedding model.
        # 
        # Non-empty values do not support leading or trailing spaces. Any non-empty value other than the preceding values causes parameter validation to fail.
        self.model_type = model_type
        # The start date of the custom query. The format is yyyy-MM-dd. The date is interpreted as a calendar day in the Asia/Shanghai (UTC+8) time zone and includes the current day. The value is a date string and does not include hours, minutes, seconds, or a time zone suffix.
        # 
        # **This parameter can be specified only when StatDateType is set to 1d, and it must be specified or omitted together with EndDate.** The start date cannot be later than the end date. The total number of days, including the start and end dates, must be between 1 and 90. If both parameters are omitted, the cumulative usage for today is queried. If you do not use a custom date, omit these two parameters directly. Do not pass empty strings or blank spaces.
        self.start_date = start_date
        # The statistical window. This parameter is required, has no default value, is case-sensitive, and does not support leading or trailing spaces. Time boundaries are calculated based on **Asia/Shanghai (UTC+8)**.
        # 
        # - 24h: The last 24 hours up to the most recent available statistical cutoff time. The cutoff time corresponds to the current hour or the previous hour.
        # - 1d: If the start and end dates are not specified, the cumulative usage for today is queried. If both StartDate and EndDate are specified, the usage for the specified calendar day range is queried.
        # - 1w: The last 7 days up to the day of the request. If the statistical results for the current day are unavailable, the results from the previous day are not used.
        # - 30d: The last 30 days up to the day of the request. If the statistical results for the current day are unavailable, the results from the previous day are not used.
        # - 1y: The statistical results for the last 365 days. If the results for the current year are unavailable, the statistical results for the previous year may be returned, and the actual coverage may be earlier than the day of the request. This API does not return the statistical cutoff time for this result, so you cannot use it to confirm whether the data has been updated to the current day.
        # 
        # **Only 1d supports custom date ranges**. Do not specify start and end dates for other windows.
        # 
        # This parameter is required.
        self.stat_date_type = stat_date_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_type is not None:
            result['BizType'] = self.biz_type

        if self.end_date is not None:
            result['EndDate'] = self.end_date

        if self.model_type is not None:
            result['ModelType'] = self.model_type

        if self.start_date is not None:
            result['StartDate'] = self.start_date

        if self.stat_date_type is not None:
            result['StatDateType'] = self.stat_date_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizType') is not None:
            self.biz_type = m.get('BizType')

        if m.get('EndDate') is not None:
            self.end_date = m.get('EndDate')

        if m.get('ModelType') is not None:
            self.model_type = m.get('ModelType')

        if m.get('StartDate') is not None:
            self.start_date = m.get('StartDate')

        if m.get('StatDateType') is not None:
            self.stat_date_type = m.get('StatDateType')

        return self

