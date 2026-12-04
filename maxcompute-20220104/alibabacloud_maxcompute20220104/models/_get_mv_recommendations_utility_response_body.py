# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class GetMvRecommendationsUtilityResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetMvRecommendationsUtilityResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The statistics on jobs and compute volume for materialized view recommendations.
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
            temp_model = main_models.GetMvRecommendationsUtilityResponseBodyData()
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

class GetMvRecommendationsUtilityResponseBodyData(DaraModel):
    def __init__(
        self,
        calculation_rate: float = None,
        cost_cu_rate: float = None,
        cse_total_calculation: float = None,
        cse_total_calculation_unit: str = None,
        ds: str = None,
        effected_calculation: float = None,
        effected_calculation_unit: str = None,
        effected_cost_cu: float = None,
        effected_instance_count: int = None,
        project_name: str = None,
        total_calculation: float = None,
        total_calculation_unit: str = None,
        total_cost_cu: float = None,
        total_instance_count: int = None,
    ):
        # The proportion of the compute volume of jobs that may benefit. Valid values: 0 to 1.
        self.calculation_rate = calculation_rate
        # The proportion of CU hours consumed by jobs that may benefit. Valid values: 0 to 1.
        self.cost_cu_rate = cost_cu_rate
        # The estimated compute volume required to create all recommended materialized views. For the unit, see cseTotalCalculationUnit.
        self.cse_total_calculation = cse_total_calculation
        # The conversion unit for the estimated compute volume required to create all recommended views.
        self.cse_total_calculation_unit = cse_total_calculation_unit
        # The date of the recommendation statistics, in the yyyyMMdd format.
        self.ds = ds
        # The compute volume of jobs that may benefit. For the unit, see effectedCalculationUnit.
        self.effected_calculation = effected_calculation
        # The conversion unit for the compute volume of jobs that may benefit.
        self.effected_calculation_unit = effected_calculation_unit
        # The compute resource usage consumed by jobs that may benefit, in CU hours.
        self.effected_cost_cu = effected_cost_cu
        # The number of job instances that may benefit from materialized view recommendations.
        self.effected_instance_count = effected_instance_count
        # **[Deprecated]** Do not rely on this field. This field is not populated for tenant-level aggregation.
        self.project_name = project_name
        # The compute volume of jobs within the statistical scope. For the unit, see totalCalculationUnit.
        self.total_calculation = total_calculation
        # The conversion unit for the total compute volume.
        self.total_calculation_unit = total_calculation_unit
        # The compute resource usage consumed by jobs, in CU hours.
        self.total_cost_cu = total_cost_cu
        # The number of job instances within the statistical scope.
        self.total_instance_count = total_instance_count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.calculation_rate is not None:
            result['calculationRate'] = self.calculation_rate

        if self.cost_cu_rate is not None:
            result['costCuRate'] = self.cost_cu_rate

        if self.cse_total_calculation is not None:
            result['cseTotalCalculation'] = self.cse_total_calculation

        if self.cse_total_calculation_unit is not None:
            result['cseTotalCalculationUnit'] = self.cse_total_calculation_unit

        if self.ds is not None:
            result['ds'] = self.ds

        if self.effected_calculation is not None:
            result['effectedCalculation'] = self.effected_calculation

        if self.effected_calculation_unit is not None:
            result['effectedCalculationUnit'] = self.effected_calculation_unit

        if self.effected_cost_cu is not None:
            result['effectedCostCu'] = self.effected_cost_cu

        if self.effected_instance_count is not None:
            result['effectedInstanceCount'] = self.effected_instance_count

        if self.project_name is not None:
            result['projectName'] = self.project_name

        if self.total_calculation is not None:
            result['totalCalculation'] = self.total_calculation

        if self.total_calculation_unit is not None:
            result['totalCalculationUnit'] = self.total_calculation_unit

        if self.total_cost_cu is not None:
            result['totalCostCu'] = self.total_cost_cu

        if self.total_instance_count is not None:
            result['totalInstanceCount'] = self.total_instance_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('calculationRate') is not None:
            self.calculation_rate = m.get('calculationRate')

        if m.get('costCuRate') is not None:
            self.cost_cu_rate = m.get('costCuRate')

        if m.get('cseTotalCalculation') is not None:
            self.cse_total_calculation = m.get('cseTotalCalculation')

        if m.get('cseTotalCalculationUnit') is not None:
            self.cse_total_calculation_unit = m.get('cseTotalCalculationUnit')

        if m.get('ds') is not None:
            self.ds = m.get('ds')

        if m.get('effectedCalculation') is not None:
            self.effected_calculation = m.get('effectedCalculation')

        if m.get('effectedCalculationUnit') is not None:
            self.effected_calculation_unit = m.get('effectedCalculationUnit')

        if m.get('effectedCostCu') is not None:
            self.effected_cost_cu = m.get('effectedCostCu')

        if m.get('effectedInstanceCount') is not None:
            self.effected_instance_count = m.get('effectedInstanceCount')

        if m.get('projectName') is not None:
            self.project_name = m.get('projectName')

        if m.get('totalCalculation') is not None:
            self.total_calculation = m.get('totalCalculation')

        if m.get('totalCalculationUnit') is not None:
            self.total_calculation_unit = m.get('totalCalculationUnit')

        if m.get('totalCostCu') is not None:
            self.total_cost_cu = m.get('totalCostCu')

        if m.get('totalInstanceCount') is not None:
            self.total_instance_count = m.get('totalInstanceCount')

        return self

