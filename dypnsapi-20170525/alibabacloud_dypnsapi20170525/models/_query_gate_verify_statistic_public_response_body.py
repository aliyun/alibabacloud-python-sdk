# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dypnsapi20170525 import models as main_models
from darabonba.model import DaraModel

class QueryGateVerifyStatisticPublicResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.QueryGateVerifyStatisticPublicResponseBodyData = None,
        message: str = None,
        request_id: str = None,
    ):
        # The status code. Valid values:
        # 
        # - OK: The request succeeded.
        # 
        # - Other error codes: For more information, see [Server API error codes](https://help.aliyun.com/document_detail/85198.html).
        self.code = code
        # The data that includes the total call volume, successful calls, failed calls, and unknown calls within the specified date range, along with daily usage statistics.
        self.data = data
        # The description of the status code.
        self.message = message
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Data') is not None:
            temp_model = main_models.QueryGateVerifyStatisticPublicResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class QueryGateVerifyStatisticPublicResponseBodyData(DaraModel):
    def __init__(
        self,
        day_statistic: List[main_models.QueryGateVerifyStatisticPublicResponseBodyDataDayStatistic] = None,
        total: int = None,
        total_fail: int = None,
        total_success: int = None,
        total_unknown: int = None,
    ):
        # The daily call details.
        self.day_statistic = day_statistic
        # The total number of calls within the date range.
        self.total = total
        # The number of failed calls within the date range.
        self.total_fail = total_fail
        # The number of successful calls within the date range.
        self.total_success = total_success
        # The number of unknown calls within the date range.
        self.total_unknown = total_unknown

    def validate(self):
        if self.day_statistic:
            for v1 in self.day_statistic:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['DayStatistic'] = []
        if self.day_statistic is not None:
            for k1 in self.day_statistic:
                result['DayStatistic'].append(k1.to_map() if k1 else None)

        if self.total is not None:
            result['Total'] = self.total

        if self.total_fail is not None:
            result['TotalFail'] = self.total_fail

        if self.total_success is not None:
            result['TotalSuccess'] = self.total_success

        if self.total_unknown is not None:
            result['TotalUnknown'] = self.total_unknown

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.day_statistic = []
        if m.get('DayStatistic') is not None:
            for k1 in m.get('DayStatistic'):
                temp_model = main_models.QueryGateVerifyStatisticPublicResponseBodyDataDayStatistic()
                self.day_statistic.append(temp_model.from_map(k1))

        if m.get('Total') is not None:
            self.total = m.get('Total')

        if m.get('TotalFail') is not None:
            self.total_fail = m.get('TotalFail')

        if m.get('TotalSuccess') is not None:
            self.total_success = m.get('TotalSuccess')

        if m.get('TotalUnknown') is not None:
            self.total_unknown = m.get('TotalUnknown')

        return self

class QueryGateVerifyStatisticPublicResponseBodyDataDayStatistic(DaraModel):
    def __init__(
        self,
        statistic_date_str: str = None,
        total_fail: int = None,
        total_success: int = None,
        total_unknown: int = None,
    ):
        # The date, accurate to the day. The format is YYYYMMDD, such as 20220103.
        self.statistic_date_str = statistic_date_str
        # The number of failed calls on the date.
        self.total_fail = total_fail
        # The number of successful calls on the date.
        self.total_success = total_success
        # The number of unknown calls on the date.
        self.total_unknown = total_unknown

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.statistic_date_str is not None:
            result['StatisticDateStr'] = self.statistic_date_str

        if self.total_fail is not None:
            result['TotalFail'] = self.total_fail

        if self.total_success is not None:
            result['TotalSuccess'] = self.total_success

        if self.total_unknown is not None:
            result['TotalUnknown'] = self.total_unknown

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('StatisticDateStr') is not None:
            self.statistic_date_str = m.get('StatisticDateStr')

        if m.get('TotalFail') is not None:
            self.total_fail = m.get('TotalFail')

        if m.get('TotalSuccess') is not None:
            self.total_success = m.get('TotalSuccess')

        if m.get('TotalUnknown') is not None:
            self.total_unknown = m.get('TotalUnknown')

        return self

