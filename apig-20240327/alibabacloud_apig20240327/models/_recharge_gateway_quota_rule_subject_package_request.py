# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RechargeGatewayQuotaRuleSubjectPackageRequest(DaraModel):
    def __init__(
        self,
        amount: str = None,
        client_token: str = None,
        recharge_context: str = None,
        remark: str = None,
    ):
        # The number of credits added to the supplemental package. Use a string representing a positive decimal integer.
        # 
        # This parameter is required.
        self.amount = amount
        # The idempotency token that is unique within the tenant. The token is case-sensitive, cannot be empty or contain only whitespace, and can be up to 128 UTF-8 bytes in length. Use a new token for different recharges. Retain the original token and parameters for timeout retries.
        # 
        # This parameter is required.
        self.client_token = client_token
        # The optional validation value for the recharge target. You can obtain this value by querying the usage details under the quota rule. If this value is provided, the system verifies whether the binding relationship and the associated quota period have changed. If they have changed, the recharge is rejected. If this value is not provided, the system performs the recharge based on the valid binding relationship and the current quota period at the time the request is first accepted. This parameter does not support empty strings or null values.
        self.recharge_context = recharge_context
        # The remark for this recharge. The remark can be up to 100 characters in length.
        self.remark = remark

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.amount is not None:
            result['amount'] = self.amount

        if self.client_token is not None:
            result['clientToken'] = self.client_token

        if self.recharge_context is not None:
            result['rechargeContext'] = self.recharge_context

        if self.remark is not None:
            result['remark'] = self.remark

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('amount') is not None:
            self.amount = m.get('amount')

        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        if m.get('rechargeContext') is not None:
            self.recharge_context = m.get('rechargeContext')

        if m.get('remark') is not None:
            self.remark = m.get('remark')

        return self

