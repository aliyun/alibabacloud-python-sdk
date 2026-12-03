# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class CancelAgentChatResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.CancelAgentChatResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The cancellation result.
        self.data = data
        # The error code. This field is not returned if the call is successful. If the call fails, a specific error code is returned to help identify the cause of the error.
        self.error_code = error_code
        # The error message. This field is not returned if the call is successful. If the call fails, a human-readable error description is returned.
        self.error_msg = error_msg
        # The business status code. This field is not returned if the call is successful. If the call fails, the corresponding HTTP error code is returned, such as 400, 403, 404, or 500.
        self.http_code = http_code
        # The request ID, which uniquely identifies the request and can be used for troubleshooting and log correlation.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.error_code is not None:
            result['errorCode'] = self.error_code

        if self.error_msg is not None:
            result['errorMsg'] = self.error_msg

        if self.http_code is not None:
            result['httpCode'] = self.http_code

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = main_models.CancelAgentChatResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')

        if m.get('httpCode') is not None:
            self.http_code = m.get('httpCode')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self



class CancelAgentChatResponseBodyData(DaraModel):
    def __init__(
        self,
        conversation_id: str = None,
        openclaw_cancelled: str = None,
        reason: str = None,
        run_id: str = None,
        success: bool = None,
    ):
        # The conversation ID.
        self.conversation_id = conversation_id
        # Indicates whether the cancellation request is successfully propagated to the agent runtime.
        self.openclaw_cancelled = openclaw_cancelled
        # The reason for the cancellation failure or why no cancellation occurred. An empty string is returned if the cancellation is successful. If expectedTurnId is specified and the turn has already ended, TURN_ENDED is returned.
        self.reason = reason
        # The ID of the canceled agent run. An empty string is returned if no active run is canceled.
        self.run_id = run_id
        # Indicates whether the generation is successfully stopped.
        self.success = success

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.conversation_id is not None:
            result['conversationId'] = self.conversation_id

        if self.openclaw_cancelled is not None:
            result['openclawCancelled'] = self.openclaw_cancelled

        if self.reason is not None:
            result['reason'] = self.reason

        if self.run_id is not None:
            result['runId'] = self.run_id

        if self.success is not None:
            result['success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('conversationId') is not None:
            self.conversation_id = m.get('conversationId')

        if m.get('openclawCancelled') is not None:
            self.openclaw_cancelled = m.get('openclawCancelled')

        if m.get('reason') is not None:
            self.reason = m.get('reason')

        if m.get('runId') is not None:
            self.run_id = m.get('runId')

        if m.get('success') is not None:
            self.success = m.get('success')

        return self

