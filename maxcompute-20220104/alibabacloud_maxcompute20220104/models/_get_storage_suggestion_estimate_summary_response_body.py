# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class GetStorageSuggestionEstimateSummaryResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetStorageSuggestionEstimateSummaryResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The estimation summary for the specified project. If computation is in progress, a comment is returned.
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
            temp_model = main_models.GetStorageSuggestionEstimateSummaryResponseBodyData()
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

class GetStorageSuggestionEstimateSummaryResponseBodyData(DaraModel):
    def __init__(
        self,
        comment: str = None,
        date: str = None,
        storage_cost_info_list: List[main_models.GetStorageSuggestionEstimateSummaryResponseBodyDataStorageCostInfoList] = None,
    ):
        # The prompt returned when the estimation is incomplete. You can perform a parameter query later with the original parameters after receiving this prompt.
        self.comment = comment
        # The date to which the estimation result belongs, in the yyyyMMdd format.
        self.date = date
        # The estimation results summarized by storage type and overall total.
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
        if self.comment is not None:
            result['comment'] = self.comment

        if self.date is not None:
            result['date'] = self.date

        result['storageCostInfoList'] = []
        if self.storage_cost_info_list is not None:
            for k1 in self.storage_cost_info_list:
                result['storageCostInfoList'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('comment') is not None:
            self.comment = m.get('comment')

        if m.get('date') is not None:
            self.date = m.get('date')

        self.storage_cost_info_list = []
        if m.get('storageCostInfoList') is not None:
            for k1 in m.get('storageCostInfoList'):
                temp_model = main_models.GetStorageSuggestionEstimateSummaryResponseBodyDataStorageCostInfoList()
                self.storage_cost_info_list.append(temp_model.from_map(k1))

        return self

class GetStorageSuggestionEstimateSummaryResponseBodyDataStorageCostInfoList(DaraModel):
    def __init__(
        self,
        cost_input_amount_price: float = None,
        input_amount: float = None,
        input_amount_price: float = None,
        input_amount_unit: str = None,
        price: float = None,
        price_unit: str = None,
        project: str = None,
        saved_price: float = None,
        size: float = None,
        suggested_input_amount: float = None,
        suggested_input_amount_price: float = None,
        suggested_input_amount_unit: str = None,
        suggested_price: float = None,
        suggested_size: float = None,
        suggested_unit: str = None,
        type: str = None,
        unit: str = None,
    ):
        # The difference in access cost caused by the plan change. The currency is specified by priceUnit.
        self.cost_input_amount_price = cost_input_amount_price
        # The amount of accessed data in the current plan. The unit is specified by inputAmountUnit.
        self.input_amount = input_amount
        # The current access cost. The currency is specified by priceUnit.
        self.input_amount_price = input_amount_price
        # The unit of the current accessed data amount.
        self.input_amount_unit = input_amount_unit
        # The current storage cost. The currency is specified by priceUnit.
        self.price = price
        # The currency of the cost. RMB indicates RMB. DOLLAR indicates USD.
        self.price_unit = price_unit
        # The name of the MaxCompute project to which the summary belongs.
        self.project = project
        # The estimated storage cost saved after the suggestion is applied. The currency is specified by priceUnit.
        self.saved_price = saved_price
        # The current storage capacity. The unit is specified by unit.
        self.size = size
        # The estimated amount of accessed data attributed to this storage type under the suggested plan. The unit is specified by suggestedInputAmountUnit.
        self.suggested_input_amount = suggested_input_amount
        # The estimated access cost under the suggested plan. The currency is specified by priceUnit.
        self.suggested_input_amount_price = suggested_input_amount_price
        # The unit of the estimated accessed data amount.
        self.suggested_input_amount_unit = suggested_input_amount_unit
        # The estimated storage cost after the suggested plan is applied. The currency is specified by priceUnit.
        self.suggested_price = suggested_price
        # The estimated storage capacity of this storage type after the suggestion is implemented. The unit is specified by suggestedUnit.
        self.suggested_size = suggested_size
        # The unit of the estimated storage capacity after the plan is implemented.
        self.suggested_unit = suggested_unit
        # The summary dimension. standardStorage, lowFreqStorage, and longTermStorage indicate standard, infrequent access, and long-term storage respectively. totalStorage indicates the total.
        self.type = type
        # The unit of the current storage capacity.
        self.unit = unit

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cost_input_amount_price is not None:
            result['costInputAmountPrice'] = self.cost_input_amount_price

        if self.input_amount is not None:
            result['inputAmount'] = self.input_amount

        if self.input_amount_price is not None:
            result['inputAmountPrice'] = self.input_amount_price

        if self.input_amount_unit is not None:
            result['inputAmountUnit'] = self.input_amount_unit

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

        if self.suggested_input_amount is not None:
            result['suggestedInputAmount'] = self.suggested_input_amount

        if self.suggested_input_amount_price is not None:
            result['suggestedInputAmountPrice'] = self.suggested_input_amount_price

        if self.suggested_input_amount_unit is not None:
            result['suggestedInputAmountUnit'] = self.suggested_input_amount_unit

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
        if m.get('costInputAmountPrice') is not None:
            self.cost_input_amount_price = m.get('costInputAmountPrice')

        if m.get('inputAmount') is not None:
            self.input_amount = m.get('inputAmount')

        if m.get('inputAmountPrice') is not None:
            self.input_amount_price = m.get('inputAmountPrice')

        if m.get('inputAmountUnit') is not None:
            self.input_amount_unit = m.get('inputAmountUnit')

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

        if m.get('suggestedInputAmount') is not None:
            self.suggested_input_amount = m.get('suggestedInputAmount')

        if m.get('suggestedInputAmountPrice') is not None:
            self.suggested_input_amount_price = m.get('suggestedInputAmountPrice')

        if m.get('suggestedInputAmountUnit') is not None:
            self.suggested_input_amount_unit = m.get('suggestedInputAmountUnit')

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

