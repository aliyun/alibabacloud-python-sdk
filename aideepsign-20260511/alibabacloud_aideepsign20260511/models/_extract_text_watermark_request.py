# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ExtractTextWatermarkRequest(DaraModel):
    def __init__(
        self,
        from_start: bool = None,
        subkey: str = None,
        text: str = None,
    ):
        # Specifies whether to start scanning from the beginning of the text.
        self.from_start = from_start
        # The optional custom key. The key must be 4 to 128 characters in length and can contain letters, digits, and hyphens (-). Underscores are not allowed. If this parameter is not specified, the server automatically assigns a key based on the tenant. The same key must be used for embedding and extraction to detect the watermark.
        self.subkey = subkey
        # The Base64-encoded UTF-8 text to check. The maximum size is 260 KiB based on the decoded raw UTF-8 byte count.
        # 
        # This parameter is required.
        self.text = text

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.from_start is not None:
            result['FromStart'] = self.from_start

        if self.subkey is not None:
            result['Subkey'] = self.subkey

        if self.text is not None:
            result['Text'] = self.text

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FromStart') is not None:
            self.from_start = m.get('FromStart')

        if m.get('Subkey') is not None:
            self.subkey = m.get('Subkey')

        if m.get('Text') is not None:
            self.text = m.get('Text')

        return self

