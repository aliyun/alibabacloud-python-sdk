# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class ListLogicalTablesResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.ListLogicalTablesResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The result code of the request. If the request fails, use it together with Message to troubleshoot parameter, permission, or business validation errors.
        self.code = code
        # The paginated results returned based on the filter conditions, including TotalCount and Items on the current page.
        self.data = data
        # The HTTP status code of the request. The business success depends on Success and the specific operation result.
        self.http_status_code = http_status_code
        # The result message of the request. If the request fails, use it together with Code and RequestId to locate the issue.
        self.message = message
        # The trace ID of the request. Provide this value when troubleshooting API errors. Do not use it as a model ID or an asynchronous query credential.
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
            temp_model = main_models.ListLogicalTablesResponseBodyData()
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

class ListLogicalTablesResponseBodyData(DaraModel):
    def __init__(
        self,
        items: List[main_models.ListLogicalTablesResponseBodyDataItems] = None,
        total_count: int = None,
    ):
        # The list of logical tables on the current page. An empty array is returned if no matching records are found or the last page is exceeded.
        self.items = items
        # The total number of entries that meet the filter conditions. You can stop paging when the number of retrieved entries reaches this value.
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
                temp_model = main_models.ListLogicalTablesResponseBodyDataItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListLogicalTablesResponseBodyDataItems(DaraModel):
    def __init__(
        self,
        data_domain_id: int = None,
        dev_status: str = None,
        display_name: str = None,
        model_id: int = None,
        name: str = None,
        period_type: str = None,
        sub_type: str = None,
        table_type: str = None,
    ):
        # The ID of the data domain to which the table belongs. You can add it to Query.DataDomainIds to filter tables in the same data domain.
        self.data_domain_id = data_domain_id
        # The development status of the logical table. Valid values: DRAFT (draft), DEVELOPING (developing), SUBMITTING (submitting), and SUBMITTED (submitted).
        self.dev_status = dev_status
        # The Chinese name of the logical table.
        self.display_name = display_name
        # The logical table ID. Pass it to the ModelId parameter of GetDimTable or GetFactTable based on TableType.
        self.model_id = model_id
        # The English name of the logical table.
        self.name = name
        # The period type of the logical table. Valid values: DAY (day), HOUR (hour), and MINUTE (minute).
        self.period_type = period_type
        # For DIM, valid values are NORMAL_DIM (normal), ENUM_DIM (enumeration), and VIRTUAL_DIM (virtual). For FACT, valid values are TRANSACTION_FACT (transaction), SNAPSHOT_FACT (snapshot), and ACCUMULATING_FACT (accumulating). HIERARCHY_DIM may be returned for historical hierarchy dimensions and cannot be used as a filter value for SubTypes.
        self.sub_type = sub_type
        # DIM indicates a dimension table, and FACT indicates a fact table.
        self.table_type = table_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data_domain_id is not None:
            result['DataDomainId'] = self.data_domain_id

        if self.dev_status is not None:
            result['DevStatus'] = self.dev_status

        if self.display_name is not None:
            result['DisplayName'] = self.display_name

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.name is not None:
            result['Name'] = self.name

        if self.period_type is not None:
            result['PeriodType'] = self.period_type

        if self.sub_type is not None:
            result['SubType'] = self.sub_type

        if self.table_type is not None:
            result['TableType'] = self.table_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DataDomainId') is not None:
            self.data_domain_id = m.get('DataDomainId')

        if m.get('DevStatus') is not None:
            self.dev_status = m.get('DevStatus')

        if m.get('DisplayName') is not None:
            self.display_name = m.get('DisplayName')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('PeriodType') is not None:
            self.period_type = m.get('PeriodType')

        if m.get('SubType') is not None:
            self.sub_type = m.get('SubType')

        if m.get('TableType') is not None:
            self.table_type = m.get('TableType')

        return self

