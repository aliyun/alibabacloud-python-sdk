# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class EmbedStreamingTextWatermarkResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        content: str = None,
        content_committed_bytes: int = None,
        http_status_code: str = None,
        message: str = None,
        reasoning_closed: bool = None,
        reasoning_committed_bytes: int = None,
        reasoning_content: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The business error code. A value of "OK" is returned if the request is successful.
        self.code = code
        # The cumulative watermarked body text, encoded in Base64. Use this text to completely replace the published text.
        self.content = content
        # The new body text cursor. Pass this value back exactly as received in the next frame.
        self.content_committed_bytes = content_committed_bytes
        # The HTTP status code. A value of 200 is returned if the request is successful.
        self.http_status_code = http_status_code
        # The request-level description or error cause.
        self.message = message
        # Indicates whether the reasoning channel is finalized. Pass this value back exactly as received in the next frame.
        self.reasoning_closed = reasoning_closed
        # The new reasoning cursor. Pass this value back exactly as received in the next frame.
        self.reasoning_committed_bytes = reasoning_committed_bytes
        # The cumulative watermarked reasoning text, encoded in Base64.
        self.reasoning_content = reasoning_content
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
        if self.code is not None:
            result['Code'] = self.code

        if self.content is not None:
            result['Content'] = self.content

        if self.content_committed_bytes is not None:
            result['ContentCommittedBytes'] = self.content_committed_bytes

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['Message'] = self.message

        if self.reasoning_closed is not None:
            result['ReasoningClosed'] = self.reasoning_closed

        if self.reasoning_committed_bytes is not None:
            result['ReasoningCommittedBytes'] = self.reasoning_committed_bytes

        if self.reasoning_content is not None:
            result['ReasoningContent'] = self.reasoning_content

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Content') is not None:
            self.content = m.get('Content')

        if m.get('ContentCommittedBytes') is not None:
            self.content_committed_bytes = m.get('ContentCommittedBytes')

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('ReasoningClosed') is not None:
            self.reasoning_closed = m.get('ReasoningClosed')

        if m.get('ReasoningCommittedBytes') is not None:
            self.reasoning_committed_bytes = m.get('ReasoningCommittedBytes')

        if m.get('ReasoningContent') is not None:
            self.reasoning_content = m.get('ReasoningContent')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

