# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class GetStorageSuggestionResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetStorageSuggestionResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The project-level tiered storage suggestions and pagination information.
        self.data = data
        # The error code returned when the request fails.
        self.error_code = error_code
        # The error message returned when the request fails.
        self.error_msg = error_msg
        # The HTTP status code of the request.
        self.http_code = http_code
        # The unique identifier of the API request. Provide this identifier when troubleshooting API calls.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.error_code is not None:
            result['errorCode'] = self.error_code

        if self.error_msg is not None:
            result['errorMsg'] = self.error_msg

        if self.http_code is not None:
            result['httpCode'] = self.http_code

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = main_models.GetStorageSuggestionResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')

        if m.get('httpCode') is not None:
            self.http_code = m.get('httpCode')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class GetStorageSuggestionResponseBodyData(DaraModel):
    def __init__(
        self,
        date: str = None,
        page_number: int = None,
        page_size: int = None,
        storage_suggestion_info_list: List[main_models.GetStorageSuggestionResponseBodyDataStorageSuggestionInfoList] = None,
        total_count: int = None,
    ):
        # The date corresponding to the statistical data, in the yyyyMMdd format.
        self.date = date
        # The actual page number of the current query. Pages start from 1.
        self.page_number = page_number
        # The page size used for the current query.
        self.page_size = page_size
        # The list of suggestions aggregated by project. Each record corresponds to a project.
        self.storage_suggestion_info_list = storage_suggestion_info_list
        # The total number of records that meet the filter conditions.
        self.total_count = total_count

    def validate(self):
        if self.storage_suggestion_info_list:
            for v1 in self.storage_suggestion_info_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.date is not None:
            result['date'] = self.date

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        result['storageSuggestionInfoList'] = []
        if self.storage_suggestion_info_list is not None:
            for k1 in self.storage_suggestion_info_list:
                result['storageSuggestionInfoList'].append(k1.to_map() if k1 else None)

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('date') is not None:
            self.date = m.get('date')

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        self.storage_suggestion_info_list = []
        if m.get('storageSuggestionInfoList') is not None:
            for k1 in m.get('storageSuggestionInfoList'):
                temp_model = main_models.GetStorageSuggestionResponseBodyDataStorageSuggestionInfoList()
                self.storage_suggestion_info_list.append(temp_model.from_map(k1))

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class GetStorageSuggestionResponseBodyDataStorageSuggestionInfoList(DaraModel):
    def __init__(
        self,
        create_time: int = None,
        last_access_time: int = None,
        partition: str = None,
        price: float = None,
        price_unit: str = None,
        project: str = None,
        saved_price: float = None,
        schema: str = None,
        size: float = None,
        suggested_price: float = None,
        suggested_type: str = None,
        table: str = None,
        type: str = None,
        unit: str = None,
    ):
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.create_time = create_time
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.last_access_time = last_access_time
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.partition = partition
        # The current storage cost. The currency is specified by priceUnit.
        self.price = price
        # The currency of the cost. RMB indicates Chinese yuan, and DOLLAR indicates US dollars.
        self.price_unit = price_unit
        # The name of the MaxCompute project to which the table belongs.
        self.project = project
        # The estimated storage cost saved after the suggestion is applied. The currency is specified by priceUnit.
        self.saved_price = saved_price
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.schema = schema
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.size = size
        # The estimated storage cost after the suggested plan is applied. The currency is specified by priceUnit.
        self.suggested_price = suggested_price
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.suggested_type = suggested_type
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.table = table
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.type = type
        # **[Deprecated]** Do not rely on this field. This API operation does not populate this field.
        self.unit = unit

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_time is not None:
            result['createTime'] = self.create_time

        if self.last_access_time is not None:
            result['lastAccessTime'] = self.last_access_time

        if self.partition is not None:
            result['partition'] = self.partition

        if self.price is not None:
            result['price'] = self.price

        if self.price_unit is not None:
            result['priceUnit'] = self.price_unit

        if self.project is not None:
            result['project'] = self.project

        if self.saved_price is not None:
            result['savedPrice'] = self.saved_price

        if self.schema is not None:
            result['schema'] = self.schema

        if self.size is not None:
            result['size'] = self.size

        if self.suggested_price is not None:
            result['suggestedPrice'] = self.suggested_price

        if self.suggested_type is not None:
            result['suggestedType'] = self.suggested_type

        if self.table is not None:
            result['table'] = self.table

        if self.type is not None:
            result['type'] = self.type

        if self.unit is not None:
            result['unit'] = self.unit

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

        if m.get('lastAccessTime') is not None:
            self.last_access_time = m.get('lastAccessTime')

        if m.get('partition') is not None:
            self.partition = m.get('partition')

        if m.get('price') is not None:
            self.price = m.get('price')

        if m.get('priceUnit') is not None:
            self.price_unit = m.get('priceUnit')

        if m.get('project') is not None:
            self.project = m.get('project')

        if m.get('savedPrice') is not None:
            self.saved_price = m.get('savedPrice')

        if m.get('schema') is not None:
            self.schema = m.get('schema')

        if m.get('size') is not None:
            self.size = m.get('size')

        if m.get('suggestedPrice') is not None:
            self.suggested_price = m.get('suggestedPrice')

        if m.get('suggestedType') is not None:
            self.suggested_type = m.get('suggestedType')

        if m.get('table') is not None:
            self.table = m.get('table')

        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('unit') is not None:
            self.unit = m.get('unit')

        return self

