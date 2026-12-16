# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_apig20240327 import models as main_models
from darabonba.model import DaraModel

class ChangeGatewaySpecResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.ChangeGatewaySpecResponseBodyData = None,
        message: str = None,
        request_id: str = None,
    ):
        # Ok indicates that the transaction has been accepted. If the call fails, handle the error based on the HTTP status code and specific error code.
        self.code = code
        # Returned when the order ID can be determined, and contains the string orderId. Omitted when the transaction is accepted but the order ID cannot be determined.
        self.data = data
        # The specific cause returned when the call fails. This field is omitted in a successful response. The example shows the error description returned when the specified gateway does not exist.
        self.message = message
        # The unique identifier for this API call. You can provide this ID when troubleshooting request issues.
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
            temp_model = main_models.ChangeGatewaySpecResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class ChangeGatewaySpecResponseBodyData(DaraModel):
    def __init__(
        self,
        order_id: str = None,
    ):
        # Optional. Returned when the transaction is accepted and the unique order ID can be determined. If omitted, you can query the order in the Order Center by gateway instance and submission time.
        self.order_id = order_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.order_id is not None:
            result['orderId'] = self.order_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('orderId') is not None:
            self.order_id = m.get('orderId')

        return self

