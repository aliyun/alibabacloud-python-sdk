# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class EmbedTextWatermarkRequest(DaraModel):
    def __init__(
        self,
        content: str = None,
        subkey: str = None,
    ):
        # The Base64-encoded UTF-8 text. The maximum size of the decoded raw UTF-8 bytes is 64 KiB.
        # 
        # This parameter is required.
        self.content = content
        # The optional custom key, which must be 4 to 128 characters in length and can contain only letters, digits, and hyphens. Underscores are not allowed. If this parameter is not specified, the server automatically assigns a key based on the tenant. The same key must be used for embedding and extraction to ensure successful detection.
        self.subkey = subkey

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['Content'] = self.content

        if self.subkey is not None:
            result['Subkey'] = self.subkey

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Content') is not None:
            self.content = m.get('Content')

        if m.get('Subkey') is not None:
            self.subkey = m.get('Subkey')

        return self

