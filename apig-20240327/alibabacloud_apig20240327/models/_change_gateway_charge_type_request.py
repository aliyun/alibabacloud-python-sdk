# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ChangeGatewayChargeTypeRequest(DaraModel):
    def __init__(
        self,
        charge_type: str = None,
    ):
        # The target billing method. Only PREPAY is supported. The subscription period is fixed at one month and auto-renewal is disabled.
        # 
        # This parameter is required.
        self.charge_type = charge_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.charge_type is not None:
            result['chargeType'] = self.charge_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('chargeType') is not None:
            self.charge_type = m.get('chargeType')

        return self

