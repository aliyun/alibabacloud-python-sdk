# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class GetAutoMvUtilityByProjectResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetAutoMvUtilityByProjectResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The benefit summary of automatic materialized views within the specified range.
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
            temp_model = main_models.GetAutoMvUtilityByProjectResponseBodyData()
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

class GetAutoMvUtilityByProjectResponseBodyData(DaraModel):
    def __init__(
        self,
        count: int = None,
        date: str = None,
        saved_calculation: float = None,
        saved_calculation_price: float = None,
        saved_calculation_price_unit: str = None,
        saved_calculation_unit: str = None,
        saved_cu: float = None,
        saved_time: float = None,
        used_storage: float = None,
        used_storage_unit: str = None,
    ):
        # The number of times automatic materialized views are used to accelerate jobs.
        self.count = count
        # **[Deprecated]** Do not rely on this field. This field is not populated for range summaries.
        self.date = date
        # The amount of compute data saved. The unit is specified by savedCalculationUnit.
        self.saved_calculation = saved_calculation
        # The compute costs saved. The currency is specified by savedCalculationPriceUnit.
        self.saved_calculation_price = saved_calculation_price
        # The currency of the saved compute costs.
        self.saved_calculation_price_unit = saved_calculation_price_unit
        # The unit of the saved compute data.
        self.saved_calculation_unit = saved_calculation_unit
        # The amount of compute resources saved by automatic materialized views, in CU hours.
        self.saved_cu = saved_cu
        # The job compute time saved, in seconds.
        self.saved_time = saved_time
        # The average storage usage during the statistical period. The unit is specified by usedStorageUnit.
        self.used_storage = used_storage
        # The unit of the average storage usage.
        self.used_storage_unit = used_storage_unit

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.count is not None:
            result['count'] = self.count

        if self.date is not None:
            result['date'] = self.date

        if self.saved_calculation is not None:
            result['savedCalculation'] = self.saved_calculation

        if self.saved_calculation_price is not None:
            result['savedCalculationPrice'] = self.saved_calculation_price

        if self.saved_calculation_price_unit is not None:
            result['savedCalculationPriceUnit'] = self.saved_calculation_price_unit

        if self.saved_calculation_unit is not None:
            result['savedCalculationUnit'] = self.saved_calculation_unit

        if self.saved_cu is not None:
            result['savedCu'] = self.saved_cu

        if self.saved_time is not None:
            result['savedTime'] = self.saved_time

        if self.used_storage is not None:
            result['usedStorage'] = self.used_storage

        if self.used_storage_unit is not None:
            result['usedStorageUnit'] = self.used_storage_unit

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('count') is not None:
            self.count = m.get('count')

        if m.get('date') is not None:
            self.date = m.get('date')

        if m.get('savedCalculation') is not None:
            self.saved_calculation = m.get('savedCalculation')

        if m.get('savedCalculationPrice') is not None:
            self.saved_calculation_price = m.get('savedCalculationPrice')

        if m.get('savedCalculationPriceUnit') is not None:
            self.saved_calculation_price_unit = m.get('savedCalculationPriceUnit')

        if m.get('savedCalculationUnit') is not None:
            self.saved_calculation_unit = m.get('savedCalculationUnit')

        if m.get('savedCu') is not None:
            self.saved_cu = m.get('savedCu')

        if m.get('savedTime') is not None:
            self.saved_time = m.get('savedTime')

        if m.get('usedStorage') is not None:
            self.used_storage = m.get('usedStorage')

        if m.get('usedStorageUnit') is not None:
            self.used_storage_unit = m.get('usedStorageUnit')

        return self

