# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class EmbedMultiChannelTextWatermarkRequest(DaraModel):
    def __init__(
        self,
        content: str = None,
        prompt: str = None,
        reasoning_content: str = None,
    ):
        # The **Base64-encoded content channel**. At least one of the three channels must be non-empty.
        self.content = content
        # The **Base64-encoded prompt channel**.
        self.prompt = prompt
        # The **Base64-encoded reasoning channel**.
        self.reasoning_content = reasoning_content

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['Content'] = self.content

        if self.prompt is not None:
            result['Prompt'] = self.prompt

        if self.reasoning_content is not None:
            result['ReasoningContent'] = self.reasoning_content

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Content') is not None:
            self.content = m.get('Content')

        if m.get('Prompt') is not None:
            self.prompt = m.get('Prompt')

        if m.get('ReasoningContent') is not None:
            self.reasoning_content = m.get('ReasoningContent')

        return self

