# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_modelstudio20260210 import models as main_models
from darabonba.model import DaraModel

class QueryPayAsYouGoQuotaRuleResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: List[main_models.QueryPayAsYouGoQuotaRuleResponseBodyData] = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The status code.
        self.code = code
        # The response data.
        self.data = data
        # The HTTP status code.
        self.http_status_code = http_status_code
        # The response message.
        self.message = message
        # Id of the request
        self.request_id = request_id
        # Indicates whether the request is successful. Valid values:
        # - true: The request is successful.
        # - false: The request fails.
        self.success = success

    def validate(self):
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        result['data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['data'].append(k1.to_map() if k1 else None)

        if self.http_status_code is not None:
            result['httpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.success is not None:
            result['success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        self.data = []
        if m.get('data') is not None:
            for k1 in m.get('data'):
                temp_model = main_models.QueryPayAsYouGoQuotaRuleResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('httpStatusCode') is not None:
            self.http_status_code = m.get('httpStatusCode')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        return self

class QueryPayAsYouGoQuotaRuleResponseBodyData(DaraModel):
    def __init__(
        self,
        acc_sub_obj_type: str = None,
        acc_sub_obj_value: str = None,
        alert_status: str = None,
        alert_threshold_amount: float = None,
        current_amount: float = None,
        status: str = None,
        threshold_amount: float = None,
    ):
        # The budget object type.
        self.acc_sub_obj_type = acc_sub_obj_type
        # The budget object.
        self.acc_sub_obj_value = acc_sub_obj_value
        # The status of the alert rule.
        self.alert_status = alert_status
        # The budget alert threshold. The value is a percentage. For example, to trigger an alert when the usage reaches 80%, set this parameter to 80.
        self.alert_threshold_amount = alert_threshold_amount
        # The current cumulative amount.
        self.current_amount = current_amount
        # Specifies whether to immediately stop the service when the budget limit is reached.
        self.status = status
        # The budget limit threshold. Unit: CNY or USD, depending on the currency of the account.
        self.threshold_amount = threshold_amount

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.acc_sub_obj_type is not None:
            result['accSubObjType'] = self.acc_sub_obj_type

        if self.acc_sub_obj_value is not None:
            result['accSubObjValue'] = self.acc_sub_obj_value

        if self.alert_status is not None:
            result['alertStatus'] = self.alert_status

        if self.alert_threshold_amount is not None:
            result['alertThresholdAmount'] = self.alert_threshold_amount

        if self.current_amount is not None:
            result['currentAmount'] = self.current_amount

        if self.status is not None:
            result['status'] = self.status

        if self.threshold_amount is not None:
            result['thresholdAmount'] = self.threshold_amount

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('accSubObjType') is not None:
            self.acc_sub_obj_type = m.get('accSubObjType')

        if m.get('accSubObjValue') is not None:
            self.acc_sub_obj_value = m.get('accSubObjValue')

        if m.get('alertStatus') is not None:
            self.alert_status = m.get('alertStatus')

        if m.get('alertThresholdAmount') is not None:
            self.alert_threshold_amount = m.get('alertThresholdAmount')

        if m.get('currentAmount') is not None:
            self.current_amount = m.get('currentAmount')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('thresholdAmount') is not None:
            self.threshold_amount = m.get('thresholdAmount')

        return self

