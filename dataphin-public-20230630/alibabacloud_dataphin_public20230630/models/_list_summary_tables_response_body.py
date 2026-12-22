# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class ListSummaryTablesResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.ListSummaryTablesResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The result code of the request. If the request fails, check Message to troubleshoot parameter, permission, or business validation errors.
        self.code = code
        # The paginated results returned based on the filter conditions, including TotalCount and Items on the current page.
        self.data = data
        # The HTTP status code of the request. The business success depends on Success and the specific operation result.
        self.http_status_code = http_status_code
        # The result message of the request. If the request fails, use Code and RequestId to locate the issue.
        self.message = message
        # The trace ID of the request. Provide this value when troubleshooting API errors. Do not use it as a model ID or asynchronous query credential.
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
            temp_model = main_models.ListSummaryTablesResponseBodyData()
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

class ListSummaryTablesResponseBodyData(DaraModel):
    def __init__(
        self,
        items: List[main_models.ListSummaryTablesResponseBodyDataItems] = None,
        total_count: int = None,
    ):
        # The list of aggregate tables on the current page. An empty array is returned if no matching records are found or the last page is exceeded.
        self.items = items
        # The total number of entries that meet the filter conditions. You can stop pagination when the number of retrieved entries reaches this value.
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
                temp_model = main_models.ListSummaryTablesResponseBodyDataItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListSummaryTablesResponseBodyDataItems(DaraModel):
    def __init__(
        self,
        biz_unit_id: int = None,
        dev_status: str = None,
        display_name: str = None,
        granularity_id: int = None,
        model_id: int = None,
        name: str = None,
        period_type: str = None,
        project_id: int = None,
    ):
        # The ID of the business unit to which the aggregate table belongs. Use this value when querying GetSummaryTable.
        self.biz_unit_id = biz_unit_id
        # The development status of the aggregate table. Valid values: DRAFT (draft), DEVELOPING (developing), and SUBMITTED (submitted).
        self.dev_status = dev_status
        # The Chinese name of the aggregate table.
        self.display_name = display_name
        # The statistical granularity ID. It can be used to identify aggregate tables of the same granularity, but cannot be used as a ModelId.
        self.granularity_id = granularity_id
        # The aggregate table ID. You can use it with BizUnitId and Env to query details, and use it with ProjectId to take the table offline or delete it.
        self.model_id = model_id
        # The English name of the aggregate table.
        self.name = name
        # The time granularity of the aggregate table. Valid values: DAY (day), HOUR (hour), and MINUTE (minute).
        self.period_type = period_type
        # The ID of the project to which the aggregate table belongs. Use this value when calling OfflineSummaryTable, DeleteSummaryTable, and subsequent GetModelAsyncResult.
        self.project_id = project_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_unit_id is not None:
            result['BizUnitId'] = self.biz_unit_id

        if self.dev_status is not None:
            result['DevStatus'] = self.dev_status

        if self.display_name is not None:
            result['DisplayName'] = self.display_name

        if self.granularity_id is not None:
            result['GranularityId'] = self.granularity_id

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.name is not None:
            result['Name'] = self.name

        if self.period_type is not None:
            result['PeriodType'] = self.period_type

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizUnitId') is not None:
            self.biz_unit_id = m.get('BizUnitId')

        if m.get('DevStatus') is not None:
            self.dev_status = m.get('DevStatus')

        if m.get('DisplayName') is not None:
            self.display_name = m.get('DisplayName')

        if m.get('GranularityId') is not None:
            self.granularity_id = m.get('GranularityId')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('PeriodType') is not None:
            self.period_type = m.get('PeriodType')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

