# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_hdr20170925 import models as main_models
from darabonba.model import DaraModel

class DescribeRecoveryPlansResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
        page_number: int = None,
        page_size: int = None,
        recovery_plans: main_models.DescribeRecoveryPlansResponseBodyRecoveryPlans = None,
        request_id: str = None,
        success: bool = None,
        total_count: int = None,
    ):
        # The response code.
        self.code = code
        # The response message.
        self.message = message
        # The current page number for paging in a paged query.
        self.page_number = page_number
        # The number of entries per page for paging in a paged query. Maximum value: 100. Default value: 10.
        self.page_size = page_size
        self.recovery_plans = recovery_plans
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success
        # The total number of recovery plans.
        self.total_count = total_count

    def validate(self):
        if self.recovery_plans:
            self.recovery_plans.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.message is not None:
            result['Message'] = self.message

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.recovery_plans is not None:
            result['RecoveryPlans'] = self.recovery_plans.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RecoveryPlans') is not None:
            temp_model = main_models.DescribeRecoveryPlansResponseBodyRecoveryPlans()
            self.recovery_plans = temp_model.from_map(m.get('RecoveryPlans'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class DescribeRecoveryPlansResponseBodyRecoveryPlans(DaraModel):
    def __init__(
        self,
        recovery_plan: List[main_models.DescribeRecoveryPlansResponseBodyRecoveryPlansRecoveryPlan] = None,
    ):
        self.recovery_plan = recovery_plan

    def validate(self):
        if self.recovery_plan:
            for v1 in self.recovery_plan:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['recoveryPlan'] = []
        if self.recovery_plan is not None:
            for k1 in self.recovery_plan:
                result['recoveryPlan'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.recovery_plan = []
        if m.get('recoveryPlan') is not None:
            for k1 in m.get('recoveryPlan'):
                temp_model = main_models.DescribeRecoveryPlansResponseBodyRecoveryPlansRecoveryPlan()
                self.recovery_plan.append(temp_model.from_map(k1))

        return self

class DescribeRecoveryPlansResponseBodyRecoveryPlansRecoveryPlan(DaraModel):
    def __init__(
        self,
        direction: str = None,
        name: str = None,
        recovery_plan_id: str = None,
        status: str = None,
    ):
        self.direction = direction
        self.name = name
        self.recovery_plan_id = recovery_plan_id
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.direction is not None:
            result['Direction'] = self.direction

        if self.name is not None:
            result['Name'] = self.name

        if self.recovery_plan_id is not None:
            result['RecoveryPlanId'] = self.recovery_plan_id

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Direction') is not None:
            self.direction = m.get('Direction')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('RecoveryPlanId') is not None:
            self.recovery_plan_id = m.get('RecoveryPlanId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

