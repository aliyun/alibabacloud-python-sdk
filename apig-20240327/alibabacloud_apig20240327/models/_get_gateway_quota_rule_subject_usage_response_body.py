# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_apig20240327 import models as main_models
from darabonba.model import DaraModel

class GetGatewayQuotaRuleSubjectUsageResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.GetGatewayQuotaRuleSubjectUsageResponseBodyData = None,
        message: str = None,
        request_id: str = None,
    ):
        # The status code.
        self.code = code
        # The response data.
        self.data = data
        # The response message.
        self.message = message
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('data') is not None:
            temp_model = main_models.GetGatewayQuotaRuleSubjectUsageResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class GetGatewayQuotaRuleSubjectUsageResponseBodyData(DaraModel):
    def __init__(
        self,
        cached_amount: int = None,
        cached_amount_decimal: float = None,
        details: main_models.GetGatewayQuotaRuleSubjectUsageResponseBodyDataDetails = None,
        input_amount: int = None,
        input_amount_decimal: float = None,
        output_amount: int = None,
        output_amount_decimal: float = None,
        over_limit: bool = None,
        period_credit: main_models.GetGatewayQuotaRuleSubjectUsageResponseBodyDataPeriodCredit = None,
        quota_dimension: str = None,
        subject_type: str = None,
        total_quota: int = None,
        used_amount: int = None,
        used_amount_decimal: float = None,
    ):
        # The total consumption of cached tokens.
        self.cached_amount = cached_amount
        # The exact total consumption of cached tokens. Decimals are supported in credit scenarios.
        self.cached_amount_decimal = cached_amount_decimal
        # The pagination of usage details.
        self.details = details
        # The total consumption of input tokens.
        self.input_amount = input_amount
        # The exact total consumption of input tokens. Decimals are supported in credit scenarios.
        self.input_amount_decimal = input_amount_decimal
        # The total consumption of output tokens.
        self.output_amount = output_amount
        # The exact total consumption of output tokens. Decimals are supported in credit scenarios.
        self.output_amount_decimal = output_amount_decimal
        # Indicates whether the limit is exceeded.
        self.over_limit = over_limit
        # The current bound period credit usage and one-time top-up conditions. This field is not returned for token rules.
        self.period_credit = period_credit
        # The quota dimension. Valid values: token, credit.
        self.quota_dimension = quota_dimension
        # The subject type. Valid values: consumer, consumer_group.
        self.subject_type = subject_type
        # The total quota of the subject.
        self.total_quota = total_quota
        # The total used quota of the subject.
        self.used_amount = used_amount
        # The exact total used quota of the subject. Decimals are supported in credit scenarios.
        self.used_amount_decimal = used_amount_decimal

    def validate(self):
        if self.details:
            self.details.validate()
        if self.period_credit:
            self.period_credit.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cached_amount is not None:
            result['cachedAmount'] = self.cached_amount

        if self.cached_amount_decimal is not None:
            result['cachedAmountDecimal'] = self.cached_amount_decimal

        if self.details is not None:
            result['details'] = self.details.to_map()

        if self.input_amount is not None:
            result['inputAmount'] = self.input_amount

        if self.input_amount_decimal is not None:
            result['inputAmountDecimal'] = self.input_amount_decimal

        if self.output_amount is not None:
            result['outputAmount'] = self.output_amount

        if self.output_amount_decimal is not None:
            result['outputAmountDecimal'] = self.output_amount_decimal

        if self.over_limit is not None:
            result['overLimit'] = self.over_limit

        if self.period_credit is not None:
            result['periodCredit'] = self.period_credit.to_map()

        if self.quota_dimension is not None:
            result['quotaDimension'] = self.quota_dimension

        if self.subject_type is not None:
            result['subjectType'] = self.subject_type

        if self.total_quota is not None:
            result['totalQuota'] = self.total_quota

        if self.used_amount is not None:
            result['usedAmount'] = self.used_amount

        if self.used_amount_decimal is not None:
            result['usedAmountDecimal'] = self.used_amount_decimal

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('cachedAmount') is not None:
            self.cached_amount = m.get('cachedAmount')

        if m.get('cachedAmountDecimal') is not None:
            self.cached_amount_decimal = m.get('cachedAmountDecimal')

        if m.get('details') is not None:
            temp_model = main_models.GetGatewayQuotaRuleSubjectUsageResponseBodyDataDetails()
            self.details = temp_model.from_map(m.get('details'))

        if m.get('inputAmount') is not None:
            self.input_amount = m.get('inputAmount')

        if m.get('inputAmountDecimal') is not None:
            self.input_amount_decimal = m.get('inputAmountDecimal')

        if m.get('outputAmount') is not None:
            self.output_amount = m.get('outputAmount')

        if m.get('outputAmountDecimal') is not None:
            self.output_amount_decimal = m.get('outputAmountDecimal')

        if m.get('overLimit') is not None:
            self.over_limit = m.get('overLimit')

        if m.get('periodCredit') is not None:
            temp_model = main_models.GetGatewayQuotaRuleSubjectUsageResponseBodyDataPeriodCredit()
            self.period_credit = temp_model.from_map(m.get('periodCredit'))

        if m.get('quotaDimension') is not None:
            self.quota_dimension = m.get('quotaDimension')

        if m.get('subjectType') is not None:
            self.subject_type = m.get('subjectType')

        if m.get('totalQuota') is not None:
            self.total_quota = m.get('totalQuota')

        if m.get('usedAmount') is not None:
            self.used_amount = m.get('usedAmount')

        if m.get('usedAmountDecimal') is not None:
            self.used_amount_decimal = m.get('usedAmountDecimal')

        return self

class GetGatewayQuotaRuleSubjectUsageResponseBodyDataPeriodCredit(DaraModel):
    def __init__(
        self,
        available: str = None,
        base: main_models.GetGatewayQuotaRuleSubjectUsageResponseBodyDataPeriodCreditBase = None,
        can_recharge: bool = None,
        package_balance: main_models.GetGatewayQuotaRuleSubjectUsageResponseBodyDataPeriodCreditPackageBalance = None,
        pending_recharge: bool = None,
        period_type: str = None,
        recharge_context: str = None,
        timezone: str = None,
        total_used: str = None,
        usage_status: str = None,
        window_alignment: str = None,
        window_end: int = None,
        window_start: int = None,
    ):
        # The sum of the remaining base quota and the remaining top-up package quota for this rule, in credits. This field is not returned when it cannot be confirmed. A missing value does not indicate 0.
        self.available = available
        # The base quota and its usage for the current period, excluding the usage covered by the top-up package.
        self.base = base
        # Indicates whether the current gateway and binding are eligible for a top-up.
        self.can_recharge = can_recharge
        # The configuration and usage of the top-up package for the current period. This field is not returned when there is no active package.
        self.package_balance = package_balance
        # Indicates whether the current top-up package has an accepted but unconfirmed top-up operation.
        self.pending_recharge = pending_recharge
        # The period type. Valid values: day, week, and month.
        self.period_type = period_type
        # The verification value that identifies the current binding and metering period. Pass this value as is in the top-up request to lock the top-up target.
        self.recharge_context = recharge_context
        # The time zone used by the rule.
        self.timezone = timezone
        # The total amount of credits actually consumed in the current period, including the usage covered by the base quota and the top-up package, as well as the overage.
        self.total_used = total_used
        # The usage status. If the usage data is abnormal, such as a format error, Invalid is returned. In this case, available is not returned, and canRecharge is false. This field is not returned when the usage is normal.
        self.usage_status = usage_status
        # The window alignment method. Valid values: calendar (natural period), epoch (custom period).
        self.window_alignment = window_alignment
        # The end time of the metering period. It is a UNIX timestamp in seconds. The top-up package expires at this time.
        self.window_end = window_end
        # The start time of the metering period. It is a UNIX timestamp in seconds.
        self.window_start = window_start

    def validate(self):
        if self.base:
            self.base.validate()
        if self.package_balance:
            self.package_balance.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.available is not None:
            result['available'] = self.available

        if self.base is not None:
            result['base'] = self.base.to_map()

        if self.can_recharge is not None:
            result['canRecharge'] = self.can_recharge

        if self.package_balance is not None:
            result['packageBalance'] = self.package_balance.to_map()

        if self.pending_recharge is not None:
            result['pendingRecharge'] = self.pending_recharge

        if self.period_type is not None:
            result['periodType'] = self.period_type

        if self.recharge_context is not None:
            result['rechargeContext'] = self.recharge_context

        if self.timezone is not None:
            result['timezone'] = self.timezone

        if self.total_used is not None:
            result['totalUsed'] = self.total_used

        if self.usage_status is not None:
            result['usageStatus'] = self.usage_status

        if self.window_alignment is not None:
            result['windowAlignment'] = self.window_alignment

        if self.window_end is not None:
            result['windowEnd'] = self.window_end

        if self.window_start is not None:
            result['windowStart'] = self.window_start

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('available') is not None:
            self.available = m.get('available')

        if m.get('base') is not None:
            temp_model = main_models.GetGatewayQuotaRuleSubjectUsageResponseBodyDataPeriodCreditBase()
            self.base = temp_model.from_map(m.get('base'))

        if m.get('canRecharge') is not None:
            self.can_recharge = m.get('canRecharge')

        if m.get('packageBalance') is not None:
            temp_model = main_models.GetGatewayQuotaRuleSubjectUsageResponseBodyDataPeriodCreditPackageBalance()
            self.package_balance = temp_model.from_map(m.get('packageBalance'))

        if m.get('pendingRecharge') is not None:
            self.pending_recharge = m.get('pendingRecharge')

        if m.get('periodType') is not None:
            self.period_type = m.get('periodType')

        if m.get('rechargeContext') is not None:
            self.recharge_context = m.get('rechargeContext')

        if m.get('timezone') is not None:
            self.timezone = m.get('timezone')

        if m.get('totalUsed') is not None:
            self.total_used = m.get('totalUsed')

        if m.get('usageStatus') is not None:
            self.usage_status = m.get('usageStatus')

        if m.get('windowAlignment') is not None:
            self.window_alignment = m.get('windowAlignment')

        if m.get('windowEnd') is not None:
            self.window_end = m.get('windowEnd')

        if m.get('windowStart') is not None:
            self.window_start = m.get('windowStart')

        return self

class GetGatewayQuotaRuleSubjectUsageResponseBodyDataPeriodCreditPackageBalance(DaraModel):
    def __init__(
        self,
        configured_quota: str = None,
        overage: str = None,
        quota: str = None,
        remaining: str = None,
        start_time: int = None,
        status: str = None,
        used: str = None,
    ):
        # The cumulative configured quota of the top-up package that has been accepted, which may include top-ups that have not yet been confirmed and delivered.
        self.configured_quota = configured_quota
        # The amount by which the top-up package usage exceeds the confirmed quota, in credits. The value is 0 if there is no overage.
        self.overage = overage
        # The confirmed and delivered quota of the top-up package, in credits. When a renewal top-up is pending confirmation, the previously confirmed quota is still displayed. This field may not be returned if the initial top-up or reset has not been confirmed.
        self.quota = quota
        # The remaining quota of the top-up package, in credits. The value is 0 if the quota is exhausted or exceeded.
        self.remaining = remaining
        # The start time of the top-up package. It is a UNIX timestamp in seconds. It is recorded during the initial top-up, remains unchanged during renewal top-ups, and is updated to the reset time when the period is reset and switched.
        self.start_time = start_time
        # The delivery status of the top-up package configuration. Pending indicates to be delivered, Unknown indicates the result is to be verified, and Effective indicates confirmed and delivered.
        self.status = status
        # The actual credit usage covered by the top-up package in the current period, including the amount that exceeds the top-up package quota.
        self.used = used

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.configured_quota is not None:
            result['configuredQuota'] = self.configured_quota

        if self.overage is not None:
            result['overage'] = self.overage

        if self.quota is not None:
            result['quota'] = self.quota

        if self.remaining is not None:
            result['remaining'] = self.remaining

        if self.start_time is not None:
            result['startTime'] = self.start_time

        if self.status is not None:
            result['status'] = self.status

        if self.used is not None:
            result['used'] = self.used

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('configuredQuota') is not None:
            self.configured_quota = m.get('configuredQuota')

        if m.get('overage') is not None:
            self.overage = m.get('overage')

        if m.get('quota') is not None:
            self.quota = m.get('quota')

        if m.get('remaining') is not None:
            self.remaining = m.get('remaining')

        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('used') is not None:
            self.used = m.get('used')

        return self

class GetGatewayQuotaRuleSubjectUsageResponseBodyDataPeriodCreditBase(DaraModel):
    def __init__(
        self,
        overage: str = None,
        quota: str = None,
        remaining: str = None,
        used: str = None,
    ):
        # The amount by which the base usage exceeds the base quota, in credits. The value is 0 if there is no overage.
        self.overage = overage
        # The base quota configured for the period rule, in credits, excluding the top-up package quota.
        self.quota = quota
        # The remaining amount of the base quota, in credits. The value is 0 if the quota is exhausted or exceeded.
        self.remaining = remaining
        # The actual credit usage covered by the base quota in the current period, including the overage of the base quota.
        self.used = used

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.overage is not None:
            result['overage'] = self.overage

        if self.quota is not None:
            result['quota'] = self.quota

        if self.remaining is not None:
            result['remaining'] = self.remaining

        if self.used is not None:
            result['used'] = self.used

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('overage') is not None:
            self.overage = m.get('overage')

        if m.get('quota') is not None:
            self.quota = m.get('quota')

        if m.get('remaining') is not None:
            self.remaining = m.get('remaining')

        if m.get('used') is not None:
            self.used = m.get('used')

        return self

class GetGatewayQuotaRuleSubjectUsageResponseBodyDataDetails(DaraModel):
    def __init__(
        self,
        items: List[main_models.GetGatewayQuotaRuleSubjectUsageResponseBodyDataDetailsItems] = None,
        page_number: int = None,
        page_size: int = None,
        total_size: int = None,
    ):
        # The list of usage details.
        self.items = items
        # The current page number.
        self.page_number = page_number
        # The current page size.
        self.page_size = page_size
        # The total number of entries.
        self.total_size = total_size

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
        result['items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['items'].append(k1.to_map() if k1 else None)

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.total_size is not None:
            result['totalSize'] = self.total_size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.items = []
        if m.get('items') is not None:
            for k1 in m.get('items'):
                temp_model = main_models.GetGatewayQuotaRuleSubjectUsageResponseBodyDataDetailsItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('totalSize') is not None:
            self.total_size = m.get('totalSize')

        return self

class GetGatewayQuotaRuleSubjectUsageResponseBodyDataDetailsItems(DaraModel):
    def __init__(
        self,
        cached_amount: int = None,
        cached_amount_decimal: float = None,
        consumer: str = None,
        input_amount: int = None,
        input_amount_decimal: float = None,
        model: str = None,
        model_card_id: str = None,
        model_source_id: str = None,
        model_source_name: str = None,
        output_amount: int = None,
        output_amount_decimal: float = None,
        request_id: str = None,
        service_id: str = None,
        start_time: str = None,
        used_amount: int = None,
        used_amount_decimal: float = None,
    ):
        # The consumption of cached tokens.
        self.cached_amount = cached_amount
        # The exact consumption of cached tokens. Decimals are supported in credit scenarios.
        self.cached_amount_decimal = cached_amount_decimal
        # The name of the consumer.
        self.consumer = consumer
        # The consumption of input tokens.
        self.input_amount = input_amount
        # The exact consumption of input tokens. Decimals are supported in credit scenarios.
        self.input_amount_decimal = input_amount_decimal
        # The name of the model.
        self.model = model
        # The ID of the executed model card.
        self.model_card_id = model_card_id
        # The ID of the model source during execution. This field is empty for legacy records.
        self.model_source_id = model_source_id
        # The snapshot of the model source name during execution.
        self.model_source_name = model_source_name
        # The consumption of output tokens.
        self.output_amount = output_amount
        # The exact consumption of output tokens. Decimals are supported in credit scenarios.
        self.output_amount_decimal = output_amount_decimal
        # The request ID.
        self.request_id = request_id
        # The ID of the executed service.
        self.service_id = service_id
        # The consumption or request time in YYYY-MM-DD format.
        self.start_time = start_time
        # The total consumption.
        self.used_amount = used_amount
        # The exact total consumption. Decimals are supported in credit scenarios.
        self.used_amount_decimal = used_amount_decimal

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cached_amount is not None:
            result['cachedAmount'] = self.cached_amount

        if self.cached_amount_decimal is not None:
            result['cachedAmountDecimal'] = self.cached_amount_decimal

        if self.consumer is not None:
            result['consumer'] = self.consumer

        if self.input_amount is not None:
            result['inputAmount'] = self.input_amount

        if self.input_amount_decimal is not None:
            result['inputAmountDecimal'] = self.input_amount_decimal

        if self.model is not None:
            result['model'] = self.model

        if self.model_card_id is not None:
            result['modelCardId'] = self.model_card_id

        if self.model_source_id is not None:
            result['modelSourceId'] = self.model_source_id

        if self.model_source_name is not None:
            result['modelSourceName'] = self.model_source_name

        if self.output_amount is not None:
            result['outputAmount'] = self.output_amount

        if self.output_amount_decimal is not None:
            result['outputAmountDecimal'] = self.output_amount_decimal

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.service_id is not None:
            result['serviceId'] = self.service_id

        if self.start_time is not None:
            result['startTime'] = self.start_time

        if self.used_amount is not None:
            result['usedAmount'] = self.used_amount

        if self.used_amount_decimal is not None:
            result['usedAmountDecimal'] = self.used_amount_decimal

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('cachedAmount') is not None:
            self.cached_amount = m.get('cachedAmount')

        if m.get('cachedAmountDecimal') is not None:
            self.cached_amount_decimal = m.get('cachedAmountDecimal')

        if m.get('consumer') is not None:
            self.consumer = m.get('consumer')

        if m.get('inputAmount') is not None:
            self.input_amount = m.get('inputAmount')

        if m.get('inputAmountDecimal') is not None:
            self.input_amount_decimal = m.get('inputAmountDecimal')

        if m.get('model') is not None:
            self.model = m.get('model')

        if m.get('modelCardId') is not None:
            self.model_card_id = m.get('modelCardId')

        if m.get('modelSourceId') is not None:
            self.model_source_id = m.get('modelSourceId')

        if m.get('modelSourceName') is not None:
            self.model_source_name = m.get('modelSourceName')

        if m.get('outputAmount') is not None:
            self.output_amount = m.get('outputAmount')

        if m.get('outputAmountDecimal') is not None:
            self.output_amount_decimal = m.get('outputAmountDecimal')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('serviceId') is not None:
            self.service_id = m.get('serviceId')

        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')

        if m.get('usedAmount') is not None:
            self.used_amount = m.get('usedAmount')

        if m.get('usedAmountDecimal') is not None:
            self.used_amount_decimal = m.get('usedAmountDecimal')

        return self

