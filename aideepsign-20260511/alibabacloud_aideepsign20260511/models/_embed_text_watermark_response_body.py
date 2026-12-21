# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class EmbedTextWatermarkResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        committed_bytes: int = None,
        content: str = None,
        http_status_code: str = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
        watermarked: bool = None,
    ):
        # The business error code. "OK" is returned if the request is successful.
        self.code = code
        # The number of input bytes confirmed as committed by the algorithm.
        self.committed_bytes = committed_bytes
        # The text with the embedded watermark, encoded in Base64 UTF-8. This can be directly passed as the Text parameter to ExtractTextWatermark. You must decode it before publishing.
        self.content = content
        # The HTTP status code. A value of 200 is returned if the request is successful.
        self.http_status_code = http_status_code
        # The request-level description or error cause. For extraction operations, this provides the determination description upon success.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success
        # Indicates whether the watermark was actually embedded. A value of false indicates that the text was returned as-is because it was too short to provide sufficient embedding positions. This is not a failure.
        self.watermarked = watermarked

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.committed_bytes is not None:
            result['CommittedBytes'] = self.committed_bytes

        if self.content is not None:
            result['Content'] = self.content

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        if self.watermarked is not None:
            result['Watermarked'] = self.watermarked

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('CommittedBytes') is not None:
            self.committed_bytes = m.get('CommittedBytes')

        if m.get('Content') is not None:
            self.content = m.get('Content')

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('Watermarked') is not None:
            self.watermarked = m.get('Watermarked')

        return self

