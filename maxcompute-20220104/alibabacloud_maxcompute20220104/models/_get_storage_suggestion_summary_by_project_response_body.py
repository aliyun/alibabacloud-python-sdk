# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class GetStorageSuggestionSummaryByProjectResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetStorageSuggestionSummaryByProjectResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The tiered storage summary for the specified project.
        self.data = data
        # The error code returned when the request fails.
        self.error_code = error_code
        # The error message returned when the request fails.
        self.error_msg = error_msg
        # The HTTP status code of the request.
        self.http_code = http_code
        # The unique identifier of the API request. Provide this identifier when troubleshooting API call issues.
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
            temp_model = main_models.GetStorageSuggestionSummaryByProjectResponseBodyData()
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

class GetStorageSuggestionSummaryByProjectResponseBodyData(DaraModel):
    def __init__(
        self,
        date: str = None,
        storage_cost_info_list: List[main_models.GetStorageSuggestionSummaryByProjectResponseBodyDataStorageCostInfoList] = None,
    ):
        # The date corresponding to the statistics, in the yyyyMMdd format.
        self.date = date
        # The storage volume and costs aggregated by storage type and overall total.
        self.storage_cost_info_list = storage_cost_info_list

    def validate(self):
        if self.storage_cost_info_list:
            for v1 in self.storage_cost_info_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.date is not None:
            result['date'] = self.date

        result['storageCostInfoList'] = []
        if self.storage_cost_info_list is not None:
            for k1 in self.storage_cost_info_list:
                result['storageCostInfoList'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('date') is not None:
            self.date = m.get('date')

        self.storage_cost_info_list = []
        if m.get('storageCostInfoList') is not None:
            for k1 in m.get('storageCostInfoList'):
                temp_model = main_models.GetStorageSuggestionSummaryByProjectResponseBodyDataStorageCostInfoList()
                self.storage_cost_info_list.append(temp_model.from_map(k1))

        return self

class GetStorageSuggestionSummaryByProjectResponseBodyDataStorageCostInfoList(DaraModel):
    def __init__(
        self,
        price: float = None,
        price_unit: str = None,
        project: str = None,
        saved_price: float = None,
        size: float = None,
        suggested_price: float = None,
        suggested_size: float = None,
        suggested_unit: str = None,
        type: str = None,
        unit: str = None,
    ):
        # The current storage cost. The currency is indicated by priceUnit.
        self.price = price
        # The currency of the cost. RMB indicates Chinese yuan, and DOLLAR indicates US dollars.
        self.price_unit = price_unit
        # The name of the MaxCompute project to which this summary belongs.
        self.project = project
        # The estimated storage cost saved after applying the suggestion. The currency is indicated by priceUnit.
        self.saved_price = saved_price
        # The current storage volume. The unit is indicated by unit.
        self.size = size
        # The estimated storage cost after applying the suggested plan. The currency is indicated by priceUnit.
        self.suggested_price = suggested_price
        # The estimated storage volume of this storage type after implementing the suggestion. The unit is indicated by suggestedUnit.
        self.suggested_size = suggested_size
        # The unit of the estimated storage volume after the plan is implemented.
        self.suggested_unit = suggested_unit
        # The aggregation dimension. standardStorage, lowFreqStorage, and longTermStorage indicate standard, low-frequency, and long-term storage respectively, and totalStorage indicates the total.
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
        if self.price is not None:
            result['price'] = self.price

        if self.price_unit is not None:
            result['priceUnit'] = self.price_unit

        if self.project is not None:
            result['project'] = self.project

        if self.saved_price is not None:
            result['savedPrice'] = self.saved_price

        if self.size is not None:
            result['size'] = self.size

        if self.suggested_price is not None:
            result['suggestedPrice'] = self.suggested_price

        if self.suggested_size is not None:
            result['suggestedSize'] = self.suggested_size

        if self.suggested_unit is not None:
            result['suggestedUnit'] = self.suggested_unit

        if self.type is not None:
            result['type'] = self.type

        if self.unit is not None:
            result['unit'] = self.unit

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('price') is not None:
            self.price = m.get('price')

        if m.get('priceUnit') is not None:
            self.price_unit = m.get('priceUnit')

        if m.get('project') is not None:
            self.project = m.get('project')

        if m.get('savedPrice') is not None:
            self.saved_price = m.get('savedPrice')

        if m.get('size') is not None:
            self.size = m.get('size')

        if m.get('suggestedPrice') is not None:
            self.suggested_price = m.get('suggestedPrice')

        if m.get('suggestedSize') is not None:
            self.suggested_size = m.get('suggestedSize')

        if m.get('suggestedUnit') is not None:
            self.suggested_unit = m.get('suggestedUnit')

        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('unit') is not None:
            self.unit = m.get('unit')

        return self

