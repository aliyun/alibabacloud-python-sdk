# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteAlertStrategyRelationResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: str = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The business return code. A value of `200` indicates success. Business logic failure may also occur under HTTP `200`. For example, when the region to which the account belongs does not match the requested region, the business code is the string `403`. The success example of this field and the failure example of `Message` correspond to two independent calls. For field examples concatenated by supporting tools, check them item by item. The success response is based on the return of the same successful call.
        self.code = code
        # The name of the alert returned when the notification policy is successfully dissociated. The value is the same as the `AlertName` in the request.
        self.data = data
        # The error message returned when the business logic fails. This field is usually omitted when the business logic succeeds. The example for this field applies only to business logic failure scenarios under HTTP `200`. When `Code` is the string `403` and `Message` contains `does not belong to this region`, it indicates that the region to which the account belongs does not match the requested region.
        self.message = message
        # The ID of the request. The field example shows a trace ID generated when the backend does not receive an upstream request ID.
        self.request_id = request_id
        # Indicates whether the business logic succeeded. A value of `true` indicates success, and a value of `false` indicates failure.
        self.success = success

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.data is not None:
            result['Data'] = self.data

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Data') is not None:
            self.data = m.get('Data')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

