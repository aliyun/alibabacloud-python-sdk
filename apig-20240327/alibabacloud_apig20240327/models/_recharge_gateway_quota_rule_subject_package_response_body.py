# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_apig20240327 import models as main_models
from darabonba.model import DaraModel

class RechargeGatewayQuotaRuleSubjectPackageResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.RechargeGatewayQuotaRuleSubjectPackageResponseBodyData = None,
        message: str = None,
        request_id: str = None,
    ):
        # The status code.
        self.code = code
        # The recharge operation record.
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
            temp_model = main_models.RechargeGatewayQuotaRuleSubjectPackageResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class RechargeGatewayQuotaRuleSubjectPackageResponseBodyData(DaraModel):
    def __init__(
        self,
        after_quota: str = None,
        before_quota: str = None,
        delta: str = None,
        operation_id: str = None,
        operation_time: int = None,
        operation_type: str = None,
        operator: str = None,
        period_type: str = None,
        previous_period_type: str = None,
        previous_window_end: int = None,
        previous_window_start: int = None,
        remark: str = None,
        reset_reason: str = None,
        status: str = None,
        window_end: int = None,
        window_start: int = None,
    ):
        # The configured quota of the supplemental package after the operation, in credits. This value includes the used quota.
        self.after_quota = after_quota
        # The configured quota of the supplemental package before the operation, in credits.
        self.before_quota = before_quota
        # The number of credits added in this operation. The value is 0 for a reset.
        self.delta = delta
        # The ID of the operation record. Idempotent retries return the same ID.
        self.operation_id = operation_id
        # The time when the operation was accepted. The value is a UNIX timestamp in seconds.
        self.operation_time = operation_time
        # The operation type. RECHARGE indicates a recharge. RESET indicates a reset.
        self.operation_type = operation_type
        # The ID of the operator. For Alibaba Cloud accounts and RAM users, the caller UID is returned. For STS calls, the role ID is returned.
        self.operator = operator
        # The period type to which this operation belongs.
        self.period_type = period_type
        # The period type before the reset. This field is related to resets and is not returned for normal recharges.
        self.previous_period_type = previous_period_type
        # The end time of the period before the reset. The value is a UNIX timestamp in seconds. This field is related to resets and is not returned for normal recharges.
        self.previous_window_end = previous_window_end
        # The start time of the period before the reset. The value is a UNIX timestamp in seconds. This field is related to resets and is not returned for normal recharges.
        self.previous_window_start = previous_window_start
        # The remark for this recharge. The remark can be up to 100 characters in length.
        self.remark = remark
        # The source of the reset. MANUAL_RESET indicates a manual reset. ENABLE_CLEAR_HISTORY indicates that historical usage is cleared upon enabling. This field is related to resets and is not returned for normal recharges.
        self.reset_reason = reset_reason
        # The delivery status. Pending indicates pending delivery. Unknown indicates that the result is pending verification. Effective indicates that the delivery is confirmed. ExpiredBeforeApply indicates that the operation expired before taking effect.
        self.status = status
        # The end time of the period to which the operation belongs. The value is a UNIX timestamp in seconds. After a reset changes the period, the original record still returns the original period.
        self.window_end = window_end
        # The start time of the period to which the operation belongs. The value is a UNIX timestamp in seconds.
        self.window_start = window_start

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.after_quota is not None:
            result['afterQuota'] = self.after_quota

        if self.before_quota is not None:
            result['beforeQuota'] = self.before_quota

        if self.delta is not None:
            result['delta'] = self.delta

        if self.operation_id is not None:
            result['operationId'] = self.operation_id

        if self.operation_time is not None:
            result['operationTime'] = self.operation_time

        if self.operation_type is not None:
            result['operationType'] = self.operation_type

        if self.operator is not None:
            result['operator'] = self.operator

        if self.period_type is not None:
            result['periodType'] = self.period_type

        if self.previous_period_type is not None:
            result['previousPeriodType'] = self.previous_period_type

        if self.previous_window_end is not None:
            result['previousWindowEnd'] = self.previous_window_end

        if self.previous_window_start is not None:
            result['previousWindowStart'] = self.previous_window_start

        if self.remark is not None:
            result['remark'] = self.remark

        if self.reset_reason is not None:
            result['resetReason'] = self.reset_reason

        if self.status is not None:
            result['status'] = self.status

        if self.window_end is not None:
            result['windowEnd'] = self.window_end

        if self.window_start is not None:
            result['windowStart'] = self.window_start

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('afterQuota') is not None:
            self.after_quota = m.get('afterQuota')

        if m.get('beforeQuota') is not None:
            self.before_quota = m.get('beforeQuota')

        if m.get('delta') is not None:
            self.delta = m.get('delta')

        if m.get('operationId') is not None:
            self.operation_id = m.get('operationId')

        if m.get('operationTime') is not None:
            self.operation_time = m.get('operationTime')

        if m.get('operationType') is not None:
            self.operation_type = m.get('operationType')

        if m.get('operator') is not None:
            self.operator = m.get('operator')

        if m.get('periodType') is not None:
            self.period_type = m.get('periodType')

        if m.get('previousPeriodType') is not None:
            self.previous_period_type = m.get('previousPeriodType')

        if m.get('previousWindowEnd') is not None:
            self.previous_window_end = m.get('previousWindowEnd')

        if m.get('previousWindowStart') is not None:
            self.previous_window_start = m.get('previousWindowStart')

        if m.get('remark') is not None:
            self.remark = m.get('remark')

        if m.get('resetReason') is not None:
            self.reset_reason = m.get('resetReason')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('windowEnd') is not None:
            self.window_end = m.get('windowEnd')

        if m.get('windowStart') is not None:
            self.window_start = m.get('windowStart')

        return self

