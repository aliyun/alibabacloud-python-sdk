# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ExtractTextWatermarkRequest(DaraModel):
    def __init__(
        self,
        from_start: bool = None,
        include_points: bool = None,
        text: str = None,
    ):
        # Specifies whether to start scanning from the beginning of the text.
        self.from_start = from_start
        # Specifies whether to return the hit point details in PointsDetailJson.
        self.include_points = include_points
        # The Base64-encoded UTF-8 text to be detected. The size limit is 260 KiB based on the decoded raw UTF-8 byte count.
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

        if self.include_points is not None:
            result['IncludePoints'] = self.include_points

        if self.text is not None:
            result['Text'] = self.text

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FromStart') is not None:
            self.from_start = m.get('FromStart')

        if m.get('IncludePoints') is not None:
            self.include_points = m.get('IncludePoints')

        if m.get('Text') is not None:
            self.text = m.get('Text')

        return self

