# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateGatewayResponseBody(DaraModel):
    def __init__(
        self,
        buy_url: str = None,
        code: str = None,
        gateway_id: str = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The purchase URL.
        self.buy_url = buy_url
        # The HTTP status code. A status code of 200 indicates that the request is successful.
        self.code = code
        # The ID of the gateway.
        self.gateway_id = gateway_id
        # The description of the request result.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.buy_url is not None:
            result['BuyURL'] = self.buy_url

        if self.code is not None:
            result['Code'] = self.code

        if self.gateway_id is not None:
            result['GatewayId'] = self.gateway_id

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BuyURL') is not None:
            self.buy_url = m.get('BuyURL')

        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('GatewayId') is not None:
            self.gateway_id = m.get('GatewayId')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

