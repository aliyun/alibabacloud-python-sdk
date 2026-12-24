# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Any

from darabonba.model import DaraModel

class RunDecisionModelResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: Any = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The call result code. Returns the string `200` if the call is successful, or the corresponding error code if the call fails.
        self.code = code
        # The structured results returned by the model. `model` indicates the model actually used, and `answers` stores the answers by question ID. For example, you can retrieve the refund status from `Data.answers.refund.choice`. `usage` indicates the token usage for the entire call, and `latency_ms` indicates the model processing duration in milliseconds.
        self.data = data
        # The call result message. Returns `successful` if the call is successful, or the error details if the call fails.
        self.message = message
        # The request ID of the API call. Provide this value when troubleshooting call issues. `Data.request_id` is the model request ID.
        self.request_id = request_id
        # Indicates whether the request is successful. `true` indicates success, and `false` indicates failure.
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

