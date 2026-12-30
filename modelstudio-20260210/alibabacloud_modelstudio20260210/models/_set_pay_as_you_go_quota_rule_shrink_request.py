# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SetPayAsYouGoQuotaRuleShrinkRequest(DaraModel):
    def __init__(
        self,
        acc_sub_obj_type: str = None,
        acc_sub_obj_values_shrink: str = None,
        alert_status: str = None,
        alert_threshold_amount: float = None,
        status: str = None,
        threshold_amount: float = None,
    ):
        # The budget object type. Valid values:
        # 
        # - uid
        # 
        # - workSpaceId
        # 
        # - apiKeyId
        # 
        # This parameter is required.
        self.acc_sub_obj_type = acc_sub_obj_type
        # The list of budget objects.
        # 
        # - If accSubObjType is set to uid, specify the UID of the Alibaba Cloud account that initiates the request.
        # 
        # - If accSubObjType is set to workSpaceId, specify the workspace ID.
        # 
        # - If accSubObjType is set to apiKeyId, specify the API key ID.
        self.acc_sub_obj_values_shrink = acc_sub_obj_values_shrink
        # The status of the alert rule. Valid values:
        # 
        # - active: Valid.
        # 
        # - disabled: Disabled.
        # 
        # This parameter is required.
        self.alert_status = alert_status
        # The budget alert threshold. Specify a percentage value. For example, to set the alert threshold to 80%, enter 80.
        # 
        # This parameter is required.
        self.alert_threshold_amount = alert_threshold_amount
        # Specifies whether to immediately stop services when the budget is reached. Valid values:
        # 
        # - active: Enabled.
        # 
        # - disabled: Disabled.
        # >Notice: If AlertStatus is set to disabled, the server forcibly sets this parameter to disabled. If alerting is disabled, the start and stop feature is also disabled.
        # 
        # This parameter is required.
        self.status = status
        # The upper limit threshold of the budget. Unit: CNY or USD, depending on the currency of the customer.
        # 
        # This parameter is required.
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

        if self.acc_sub_obj_values_shrink is not None:
            result['accSubObjValues'] = self.acc_sub_obj_values_shrink

        if self.alert_status is not None:
            result['alertStatus'] = self.alert_status

        if self.alert_threshold_amount is not None:
            result['alertThresholdAmount'] = self.alert_threshold_amount

        if self.status is not None:
            result['status'] = self.status

        if self.threshold_amount is not None:
            result['thresholdAmount'] = self.threshold_amount

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('accSubObjType') is not None:
            self.acc_sub_obj_type = m.get('accSubObjType')

        if m.get('accSubObjValues') is not None:
            self.acc_sub_obj_values_shrink = m.get('accSubObjValues')

        if m.get('alertStatus') is not None:
            self.alert_status = m.get('alertStatus')

        if m.get('alertThresholdAmount') is not None:
            self.alert_threshold_amount = m.get('alertThresholdAmount')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('thresholdAmount') is not None:
            self.threshold_amount = m.get('thresholdAmount')

        return self

