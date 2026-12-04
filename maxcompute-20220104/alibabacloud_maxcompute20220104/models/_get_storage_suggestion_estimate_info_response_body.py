# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class GetStorageSuggestionEstimateInfoResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetStorageSuggestionEstimateInfoResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The estimation results for tables and partitions. If the calculation is in progress, the comment field is returned.
        self.data = data
        # The error code returned when the request fails.
        self.error_code = error_code
        # The error message returned when the request fails.
        self.error_msg = error_msg
        # The HTTP status code of the request.
        self.http_code = http_code
        # The unique identifier of the API request. You can provide this identifier when troubleshooting call issues.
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
            temp_model = main_models.GetStorageSuggestionEstimateInfoResponseBodyData()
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

class GetStorageSuggestionEstimateInfoResponseBodyData(DaraModel):
    def __init__(
        self,
        comment: str = None,
        date: str = None,
        page_number: int = None,
        page_size: int = None,
        storage_suggestion_info_list: List[main_models.GetStorageSuggestionEstimateInfoResponseBodyDataStorageSuggestionInfoList] = None,
        total_count: int = None,
    ):
        # The prompt returned when the estimation is not yet complete. After receiving this prompt, you can perform a parameter query later with the original parameters.
        self.comment = comment
        # The date to which the estimation results belong, in the yyyyMMdd format.
        self.date = date
        # The actual page number of the current query. Pages start from 1.
        self.page_number = page_number
        # The page size used for the current query.
        self.page_size = page_size
        # The list of estimated storage and access costs for tables or partitions.
        self.storage_suggestion_info_list = storage_suggestion_info_list
        # The total number of records that meet the filtering conditions.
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
        if self.comment is not None:
            result['comment'] = self.comment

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
        if m.get('comment') is not None:
            self.comment = m.get('comment')

        if m.get('date') is not None:
            self.date = m.get('date')

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        self.storage_suggestion_info_list = []
        if m.get('storageSuggestionInfoList') is not None:
            for k1 in m.get('storageSuggestionInfoList'):
                temp_model = main_models.GetStorageSuggestionEstimateInfoResponseBodyDataStorageSuggestionInfoList()
                self.storage_suggestion_info_list.append(temp_model.from_map(k1))

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class GetStorageSuggestionEstimateInfoResponseBodyDataStorageSuggestionInfoList(DaraModel):
    def __init__(
        self,
        create_time: int = None,
        input_amount_cost_price: float = None,
        input_amount_price: float = None,
        input_amount_suggested_price: float = None,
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
        total_frequency: int = None,
        total_input_amount: float = None,
        total_input_amount_unit: str = None,
        total_saved_price: float = None,
        type: str = None,
        unit: str = None,
    ):
        # The creation time of the table or partition, represented as a UNIX timestamp in seconds.
        self.create_time = create_time
        # The difference in access cost caused by the plan change. The currency is specified by the priceUnit field.
        self.input_amount_cost_price = input_amount_cost_price
        # The access cost under the current plan. The currency is specified by the priceUnit field.
        self.input_amount_price = input_amount_price
        # The estimated access cost after the storage type is changed. The currency is specified by the priceUnit field.
        self.input_amount_suggested_price = input_amount_suggested_price
        # The most recent recorded access time, represented as a UNIX timestamp in seconds.
        self.last_access_time = last_access_time
        # The partition expression. This field may not be returned for table-level records.
        self.partition = partition
        # The current storage cost. The currency is specified by the priceUnit field.
        self.price = price
        # The currency of the cost. RMB indicates Chinese yuan, and DOLLAR indicates US dollar.
        self.price_unit = price_unit
        # The name of the MaxCompute project to which the table belongs.
        self.project = project
        # The estimated storage cost savings after the recommendation is applied. The currency is specified by the priceUnit field.
        self.saved_price = saved_price
        # The name of the schema to which the table belongs.
        self.schema = schema
        # The current storage volume. The unit is specified by the unit field.
        self.size = size
        # The estimated storage cost after the recommended plan is applied. The currency is specified by the priceUnit field.
        self.suggested_price = suggested_price
        # The recommended storage type. The valid values are the same as those of the type field.
        self.suggested_type = suggested_type
        # The table name.
        self.table = table
        # The number of accesses within the statistical window.
        self.total_frequency = total_frequency
        # The volume of accessed data within the statistical window. The unit is specified by the totalInputAmountUnit field.
        self.total_input_amount = total_input_amount
        # The unit of the accessed data volume.
        self.total_input_amount_unit = total_input_amount_unit
        # The estimated total cost savings after accounting for changes in both storage and access costs. The currency is specified by the priceUnit field.
        self.total_saved_price = total_saved_price
        # The current storage type. Valid values: standardStorage (standard storage), lowFreqStorage (infrequent access storage), and longTermStorage (long-term storage).
        self.type = type
        # The unit of the current storage volume.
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

        if self.input_amount_cost_price is not None:
            result['inputAmountCostPrice'] = self.input_amount_cost_price

        if self.input_amount_price is not None:
            result['inputAmountPrice'] = self.input_amount_price

        if self.input_amount_suggested_price is not None:
            result['inputAmountSuggestedPrice'] = self.input_amount_suggested_price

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

        if self.total_frequency is not None:
            result['totalFrequency'] = self.total_frequency

        if self.total_input_amount is not None:
            result['totalInputAmount'] = self.total_input_amount

        if self.total_input_amount_unit is not None:
            result['totalInputAmountUnit'] = self.total_input_amount_unit

        if self.total_saved_price is not None:
            result['totalSavedPrice'] = self.total_saved_price

        if self.type is not None:
            result['type'] = self.type

        if self.unit is not None:
            result['unit'] = self.unit

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

        if m.get('inputAmountCostPrice') is not None:
            self.input_amount_cost_price = m.get('inputAmountCostPrice')

        if m.get('inputAmountPrice') is not None:
            self.input_amount_price = m.get('inputAmountPrice')

        if m.get('inputAmountSuggestedPrice') is not None:
            self.input_amount_suggested_price = m.get('inputAmountSuggestedPrice')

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

        if m.get('totalFrequency') is not None:
            self.total_frequency = m.get('totalFrequency')

        if m.get('totalInputAmount') is not None:
            self.total_input_amount = m.get('totalInputAmount')

        if m.get('totalInputAmountUnit') is not None:
            self.total_input_amount_unit = m.get('totalInputAmountUnit')

        if m.get('totalSavedPrice') is not None:
            self.total_saved_price = m.get('totalSavedPrice')

        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('unit') is not None:
            self.unit = m.get('unit')

        return self

