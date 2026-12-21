# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class EmbedMultiChannelTextWatermarkResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        content: str = None,
        content_committed_bytes: int = None,
        content_watermarked: bool = None,
        http_status_code: str = None,
        message: str = None,
        reasoning_committed_bytes: int = None,
        reasoning_content: str = None,
        reasoning_watermarked: bool = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The business error code. "OK" is returned if the request is successful.
        self.code = code
        # The watermarked content channel. The value is Base64-encoded UTF-8 text and must be decoded before publishing.
        self.content = content
        # The number of committed bytes in the content channel.
        self.content_committed_bytes = content_committed_bytes
        # Indicates whether the content channel was actually watermarked.
        self.content_watermarked = content_watermarked
        # The HTTP status code. A value of 200 is returned if the request is successful.
        self.http_status_code = http_status_code
        # The request-level description or error cause. For extraction operations, this provides the determination description when the request is successful.
        self.message = message
        # The number of committed bytes in the reasoning channel.
        self.reasoning_committed_bytes = reasoning_committed_bytes
        # The watermarked reasoning channel. The value is Base64-encoded UTF-8 text.
        self.reasoning_content = reasoning_content
        # Indicates whether the reasoning channel was actually watermarked.
        self.reasoning_watermarked = reasoning_watermarked
        # The **request ID**.
        self.request_id = request_id
        # **Indicates whether the request is successful**.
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

        if self.content_watermarked is not None:
            result['ContentWatermarked'] = self.content_watermarked

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['Message'] = self.message

        if self.reasoning_committed_bytes is not None:
            result['ReasoningCommittedBytes'] = self.reasoning_committed_bytes

        if self.reasoning_content is not None:
            result['ReasoningContent'] = self.reasoning_content

        if self.reasoning_watermarked is not None:
            result['ReasoningWatermarked'] = self.reasoning_watermarked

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

        if m.get('ContentWatermarked') is not None:
            self.content_watermarked = m.get('ContentWatermarked')

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('ReasoningCommittedBytes') is not None:
            self.reasoning_committed_bytes = m.get('ReasoningCommittedBytes')

        if m.get('ReasoningContent') is not None:
            self.reasoning_content = m.get('ReasoningContent')

        if m.get('ReasoningWatermarked') is not None:
            self.reasoning_watermarked = m.get('ReasoningWatermarked')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

