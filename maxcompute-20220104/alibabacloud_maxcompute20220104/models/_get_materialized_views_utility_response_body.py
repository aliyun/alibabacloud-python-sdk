# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class GetMaterializedViewsUtilityResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetMaterializedViewsUtilityResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The summary results of materialized view benefits.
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
            temp_model = main_models.GetMaterializedViewsUtilityResponseBodyData()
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

class GetMaterializedViewsUtilityResponseBodyData(DaraModel):
    def __init__(
        self,
        ds: str = None,
        project_name: str = None,
        saved_calculation: float = None,
        saved_calculation_price: float = None,
        saved_calculation_price_unit: str = None,
        saved_calculation_unit: str = None,
        saved_cu: float = None,
        saved_price: float = None,
        saved_price_unit: str = None,
        saved_time: float = None,
        saved_time_unit: str = None,
        usage_num: int = None,
    ):
        # The date of benefit statistics, in the yyyyMMdd format.
        self.ds = ds
        # **[Deprecated]** A single project name is not populated during summarization.
        self.project_name = project_name
        # The saved computing volume. For the unit, see savedCalculationUnit.
        self.saved_calculation = saved_calculation
        # The estimated computing costs based on the saved computing volume. For the currency, see savedCalculationPriceUnit.
        self.saved_calculation_price = saved_calculation_price
        # The currency of the estimated saved computing costs. Valid values:
        # - RMB: Chinese yuan.
        # - DOLLAR: US dollar.
        self.saved_calculation_price_unit = saved_calculation_price_unit
        # The unit of the computing volume. Valid values: B, KB, MB, GB, TB, and PB.
        self.saved_calculation_unit = saved_calculation_unit
        # The saved usage of compute resources, in CU hours.
        self.saved_cu = saved_cu
        # **[Deprecated]** The backend does not populate this field. For the estimated saved computing costs, see savedCalculationPrice.
        self.saved_price = saved_price
        # **[Deprecated]** The backend does not populate this field. For the currency, see savedCalculationPriceUnit.
        self.saved_price_unit = saved_price_unit
        # The saved computing duration of jobs. For the unit, see savedTimeUnit.
        self.saved_time = saved_time
        # The duration unit. Valid values:
        # - s: seconds.
        # - m: minutes.
        # - h: hours.
        # - d: days.
        self.saved_time_unit = saved_time_unit
        # The number of times the materialized view is used by jobs.
        self.usage_num = usage_num

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ds is not None:
            result['ds'] = self.ds

        if self.project_name is not None:
            result['projectName'] = self.project_name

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

        if self.saved_price is not None:
            result['savedPrice'] = self.saved_price

        if self.saved_price_unit is not None:
            result['savedPriceUnit'] = self.saved_price_unit

        if self.saved_time is not None:
            result['savedTime'] = self.saved_time

        if self.saved_time_unit is not None:
            result['savedTimeUnit'] = self.saved_time_unit

        if self.usage_num is not None:
            result['usageNum'] = self.usage_num

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ds') is not None:
            self.ds = m.get('ds')

        if m.get('projectName') is not None:
            self.project_name = m.get('projectName')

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

        if m.get('savedPrice') is not None:
            self.saved_price = m.get('savedPrice')

        if m.get('savedPriceUnit') is not None:
            self.saved_price_unit = m.get('savedPriceUnit')

        if m.get('savedTime') is not None:
            self.saved_time = m.get('savedTime')

        if m.get('savedTimeUnit') is not None:
            self.saved_time_unit = m.get('savedTimeUnit')

        if m.get('usageNum') is not None:
            self.usage_num = m.get('usageNum')

        return self

