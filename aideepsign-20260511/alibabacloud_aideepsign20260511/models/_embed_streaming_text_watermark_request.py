# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class EmbedStreamingTextWatermarkRequest(DaraModel):
    def __init__(
        self,
        content: str = None,
        content_committed_bytes: int = None,
        is_final: bool = None,
        prompt: str = None,
        reasoning_closed: bool = None,
        reasoning_committed_bytes: int = None,
        reasoning_content: str = None,
        subkey: str = None,
        watermarked_content: str = None,
        watermarked_reasoning_content: str = None,
    ):
        # The cumulative original body text up to the current point, encoded in Base64. At least one of this parameter and ReasoningContent must be non-empty. The total size of all decoded text must be less than or equal to 256 KiB.
        self.content = content
        # The body text cursor from the previous frame response. Set this parameter to 0 for the first frame.
        self.content_committed_bytes = content_committed_bytes
        # Specifies whether this is the final frame. Set this parameter to true for the final frame so that the algorithm finalizes and flushes all buffered content.
        self.is_final = is_final
        # The prompt, encoded in Base64. The size must be less than or equal to 64 KiB. The value must be identical to the first frame in every subsequent frame.
        self.prompt = prompt
        # The reasoning finalization flag from the previous frame response. Pass this value back exactly as received in each frame. Set this parameter to false for the first frame.
        self.reasoning_closed = reasoning_closed
        # The reasoning cursor from the previous frame response. Set this parameter to 0 for the first frame.
        self.reasoning_committed_bytes = reasoning_committed_bytes
        # The cumulative original reasoning text up to the current point, encoded in Base64.
        self.reasoning_content = reasoning_content
        # The optional custom subkey. The key must be 4 to 128 characters in length and can contain letters, digits, and hyphens (-). Underscores are not allowed. If you do not specify this parameter, the server automatically assigns a key based on the tenant. You must use the same key for embedding and extraction to successfully detect the watermark.
        self.subkey = subkey
        # The cumulative watermarked body text from the previous frame response. Pass this value back exactly as received. Leave it empty for the first frame. The size must be less than or equal to 260 KiB.
        self.watermarked_content = watermarked_content
        # The cumulative watermarked reasoning text from the previous frame response. Pass this value back exactly as received. Leave it empty for the first frame.
        self.watermarked_reasoning_content = watermarked_reasoning_content

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['Content'] = self.content

        if self.content_committed_bytes is not None:
            result['ContentCommittedBytes'] = self.content_committed_bytes

        if self.is_final is not None:
            result['IsFinal'] = self.is_final

        if self.prompt is not None:
            result['Prompt'] = self.prompt

        if self.reasoning_closed is not None:
            result['ReasoningClosed'] = self.reasoning_closed

        if self.reasoning_committed_bytes is not None:
            result['ReasoningCommittedBytes'] = self.reasoning_committed_bytes

        if self.reasoning_content is not None:
            result['ReasoningContent'] = self.reasoning_content

        if self.subkey is not None:
            result['Subkey'] = self.subkey

        if self.watermarked_content is not None:
            result['WatermarkedContent'] = self.watermarked_content

        if self.watermarked_reasoning_content is not None:
            result['WatermarkedReasoningContent'] = self.watermarked_reasoning_content

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Content') is not None:
            self.content = m.get('Content')

        if m.get('ContentCommittedBytes') is not None:
            self.content_committed_bytes = m.get('ContentCommittedBytes')

        if m.get('IsFinal') is not None:
            self.is_final = m.get('IsFinal')

        if m.get('Prompt') is not None:
            self.prompt = m.get('Prompt')

        if m.get('ReasoningClosed') is not None:
            self.reasoning_closed = m.get('ReasoningClosed')

        if m.get('ReasoningCommittedBytes') is not None:
            self.reasoning_committed_bytes = m.get('ReasoningCommittedBytes')

        if m.get('ReasoningContent') is not None:
            self.reasoning_content = m.get('ReasoningContent')

        if m.get('Subkey') is not None:
            self.subkey = m.get('Subkey')

        if m.get('WatermarkedContent') is not None:
            self.watermarked_content = m.get('WatermarkedContent')

        if m.get('WatermarkedReasoningContent') is not None:
            self.watermarked_reasoning_content = m.get('WatermarkedReasoningContent')

        return self

