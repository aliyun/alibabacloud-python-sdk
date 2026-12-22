# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class ListStatPeriodsResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.ListStatPeriodsResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The result code of the request. If the request fails, check Message together with this code to troubleshoot parameter, permission, or business validation errors.
        self.code = code
        # The paginated results returned based on the filtering conditions, including TotalCount and Items on the current page.
        self.data = data
        # The HTTP status code of the request. The business success depends on Success and the specific operation result.
        self.http_status_code = http_status_code
        # The result message of the request. If the request fails, check Code and RequestId together with this message to locate the issue.
        self.message = message
        # The tracking ID of the request. Provide this value when troubleshooting API errors. Do not use it as a model ID or an asynchronous query credential.
        self.request_id = request_id
        # Indicates whether the request is successful. If the value is false, check Code and Message. If the value is true, read Data.
        self.success = success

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

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Data') is not None:
            temp_model = main_models.ListStatPeriodsResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class ListStatPeriodsResponseBodyData(DaraModel):
    def __init__(
        self,
        items: List[main_models.ListStatPeriodsResponseBodyDataItems] = None,
        total_count: int = None,
    ):
        # The list of statistical periods on the current page. An empty array is returned if no matching records are found or the last page is exceeded.
        self.items = items
        # The total number of entries that meet the filtering conditions. You can stop pagination when the number of retrieved entries reaches this value.
        self.total_count = total_count

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['Items'].append(k1.to_map() if k1 else None)

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.items = []
        if m.get('Items') is not None:
            for k1 in m.get('Items'):
                temp_model = main_models.ListStatPeriodsResponseBodyDataItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListStatPeriodsResponseBodyDataItems(DaraModel):
    def __init__(
        self,
        calendar_code: str = None,
        calendar_name: str = None,
        description: str = None,
        display_name: str = None,
        name: str = None,
        period_end: str = None,
        period_start: str = None,
        period_type: str = None,
        stat_period_id: int = None,
    ):
        # The code of the associated calendar. This can be empty if no calendar is associated. You only need to pass StatPeriodId when creating a derived metric.
        self.calendar_code = calendar_code
        # The name of the associated calendar. This can be empty if no calendar is associated.
        self.calendar_name = calendar_name
        # The business description of the statistical period.
        self.description = description
        # The Chinese name of the statistical period.
        self.display_name = display_name
        # The English name of the statistical period.
        self.name = name
        # The end boundary defined for the statistical period. Read this together with PeriodStart and PeriodType.
        self.period_end = period_end
        # The start boundary defined for the statistical period. Read this together with PeriodEnd and PeriodType.
        self.period_start = period_start
        # The time granularity of the statistical period. Valid values: DAY (day), HOUR (hour), and MINUTE (minute).
        self.period_type = period_type
        # The statistical period ID. Use the same StatPeriodId in GetDerivedIndexOptions and BatchCreateDerivedIndexes.
        self.stat_period_id = stat_period_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.calendar_code is not None:
            result['CalendarCode'] = self.calendar_code

        if self.calendar_name is not None:
            result['CalendarName'] = self.calendar_name

        if self.description is not None:
            result['Description'] = self.description

        if self.display_name is not None:
            result['DisplayName'] = self.display_name

        if self.name is not None:
            result['Name'] = self.name

        if self.period_end is not None:
            result['PeriodEnd'] = self.period_end

        if self.period_start is not None:
            result['PeriodStart'] = self.period_start

        if self.period_type is not None:
            result['PeriodType'] = self.period_type

        if self.stat_period_id is not None:
            result['StatPeriodId'] = self.stat_period_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CalendarCode') is not None:
            self.calendar_code = m.get('CalendarCode')

        if m.get('CalendarName') is not None:
            self.calendar_name = m.get('CalendarName')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DisplayName') is not None:
            self.display_name = m.get('DisplayName')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('PeriodEnd') is not None:
            self.period_end = m.get('PeriodEnd')

        if m.get('PeriodStart') is not None:
            self.period_start = m.get('PeriodStart')

        if m.get('PeriodType') is not None:
            self.period_type = m.get('PeriodType')

        if m.get('StatPeriodId') is not None:
            self.stat_period_id = m.get('StatPeriodId')

        return self

