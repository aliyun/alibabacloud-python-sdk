# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from darabonba.model import DaraModel

class SendRcsMessageResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        code: str = None,
        message: str = None,
        model: Dict[str, Any] = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The diagnostic information returned when partial permission verification fails, used to troubleshoot denied operations. Restrict access scope and mask sensitive information when logging.
        self.access_denied_detail = access_denied_detail
        # The request processing result code. Returns OK when accepted successfully. If the call fails, troubleshoot the cause based on the error code. For example, InvalidParameter indicates invalid request parameters.
        self.code = code
        # The description of the request processing result for troubleshooting reference. Determine the acceptance result based on Success and Code.
        self.message = message
        # The business result returned when the request is accepted successfully. Save the original value of the messageId field to associate subsequent message status receipts. If a successful response lacks this field, keep the RequestId for verification to avoid automatic resending.
        self.model = model
        # The request ID of this API call. Save this value for troubleshooting. Use Model.messageId to associate message receipts.
        self.request_id = request_id
        # Specifies whether the send request has been accepted. A value of true and a Code of OK indicate that the platform has accepted the request. Refer to the corresponding status receipt to check whether the message is delivered or read.
        self.success = success

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_denied_detail is not None:
            result['AccessDeniedDetail'] = self.access_denied_detail

        if self.code is not None:
            result['Code'] = self.code

        if self.message is not None:
            result['Message'] = self.message

        if self.model is not None:
            result['Model'] = self.model

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessDeniedDetail') is not None:
            self.access_denied_detail = m.get('AccessDeniedDetail')

        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('Model') is not None:
            self.model = m.get('Model')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

