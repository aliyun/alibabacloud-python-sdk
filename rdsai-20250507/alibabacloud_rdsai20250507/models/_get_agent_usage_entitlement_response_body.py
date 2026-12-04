# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_rdsai20250507 import models as main_models
from darabonba.model import DaraModel

class GetAgentUsageEntitlementResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetAgentUsageEntitlementResponseBodyData = None,
        request_id: str = None,
    ):
        # The current plan, free quota, and pay-as-you-go instances. If a subscription plan is active, the plan edition is returned. Otherwise, the free quota for the current month and available pay-as-you-go instances are returned. The credit value is returned as a string with one decimal place.
        self.data = data
        # The ID of the request.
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
            result['Data'] = self.data.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.GetAgentUsageEntitlementResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetAgentUsageEntitlementResponseBodyData(DaraModel):
    def __init__(
        self,
        deducted_credits: str = None,
        instance_ids: List[str] = None,
        period: str = None,
        plan: str = None,
        postpay_available: bool = None,
        remaining_credits: str = None,
        reset_date: str = None,
        timezone: str = None,
        total_credits: str = None,
    ):
        # The deducted free quota for the current month, in credits.
        self.deducted_credits = deducted_credits
        # The list of available pay-as-you-go instance IDs.
        self.instance_ids = instance_ids
        # The month to which the free quota belongs, in YYYY-MM format.
        self.period = period
        # The edition of the currently active subscription plan. For example, PRO indicates the Professional Edition.
        self.plan = plan
        # Indicates whether available pay-as-you-go instances exist.
        self.postpay_available = postpay_available
        # The remaining available free quota for the current month, in credits.
        self.remaining_credits = remaining_credits
        # The date when the free quota is next reset, in YYYY-MM-DD format, calculated based on the time zone specified by Timezone.
        self.reset_date = reset_date
        # The time zone used to calculate the free quota cycle.
        self.timezone = timezone
        # The maximum free quota for the current month, in credits.
        self.total_credits = total_credits

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.deducted_credits is not None:
            result['DeductedCredits'] = self.deducted_credits

        if self.instance_ids is not None:
            result['InstanceIds'] = self.instance_ids

        if self.period is not None:
            result['Period'] = self.period

        if self.plan is not None:
            result['Plan'] = self.plan

        if self.postpay_available is not None:
            result['PostpayAvailable'] = self.postpay_available

        if self.remaining_credits is not None:
            result['RemainingCredits'] = self.remaining_credits

        if self.reset_date is not None:
            result['ResetDate'] = self.reset_date

        if self.timezone is not None:
            result['Timezone'] = self.timezone

        if self.total_credits is not None:
            result['TotalCredits'] = self.total_credits

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DeductedCredits') is not None:
            self.deducted_credits = m.get('DeductedCredits')

        if m.get('InstanceIds') is not None:
            self.instance_ids = m.get('InstanceIds')

        if m.get('Period') is not None:
            self.period = m.get('Period')

        if m.get('Plan') is not None:
            self.plan = m.get('Plan')

        if m.get('PostpayAvailable') is not None:
            self.postpay_available = m.get('PostpayAvailable')

        if m.get('RemainingCredits') is not None:
            self.remaining_credits = m.get('RemainingCredits')

        if m.get('ResetDate') is not None:
            self.reset_date = m.get('ResetDate')

        if m.get('Timezone') is not None:
            self.timezone = m.get('Timezone')

        if m.get('TotalCredits') is not None:
            self.total_credits = m.get('TotalCredits')

        return self

