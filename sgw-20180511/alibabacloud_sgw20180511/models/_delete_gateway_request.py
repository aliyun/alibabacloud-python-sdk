# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteGatewayRequest(DaraModel):
    def __init__(
        self,
        gateway_id: str = None,
        reason_detail: str = None,
        reason_type: str = None,
        security_token: str = None,
    ):
        # The gateway ID.
        # 
        # This parameter is required.
        self.gateway_id = gateway_id
        # The detailed reason for deleting the gateway.
        self.reason_detail = reason_detail
        # The reason for deleting the gateway. Valid values:
        # - REASON1: The gateway costs are too high.
        # - REASON2: The gateway was used for testing and is no longer needed.
        # - REASON3: The features or performance of the gateway do not meet business requirements.
        # - REASON4: You want to request new features for the gateway.
        self.reason_type = reason_type
        self.security_token = security_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.gateway_id is not None:
            result['GatewayId'] = self.gateway_id

        if self.reason_detail is not None:
            result['ReasonDetail'] = self.reason_detail

        if self.reason_type is not None:
            result['ReasonType'] = self.reason_type

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GatewayId') is not None:
            self.gateway_id = m.get('GatewayId')

        if m.get('ReasonDetail') is not None:
            self.reason_detail = m.get('ReasonDetail')

        if m.get('ReasonType') is not None:
            self.reason_type = m.get('ReasonType')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        return self

