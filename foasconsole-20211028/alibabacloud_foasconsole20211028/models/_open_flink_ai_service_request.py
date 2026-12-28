# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class OpenFlinkAiServiceRequest(DaraModel):
    def __init__(
        self,
        billing_mode: str = None,
        region: str = None,
    ):
        # The billing method. Valid values:
        # 
        #  * POSTPAID: pay-as-you-go by token.
        # 
        #  * POSTPAID_CREDIT: pay-as-you-go by credit.
        self.billing_mode = billing_mode
        # The region ID.
        # 
        # This parameter is required.
        self.region = region

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.billing_mode is not None:
            result['BillingMode'] = self.billing_mode

        if self.region is not None:
            result['Region'] = self.region

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BillingMode') is not None:
            self.billing_mode = m.get('BillingMode')

        if m.get('Region') is not None:
            self.region = m.get('Region')

        return self

