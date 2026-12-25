# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DownloadControlFileType(DaraModel):
    def __init__(
        self,
        category: str = None,
        file_id: str = None,
        format: str = None,
    ):
        self.category = category
        self.file_id = file_id
        self.format = format

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.category is not None:
            result['Category'] = self.category

        if self.file_id is not None:
            result['FileId'] = self.file_id

        if self.format is not None:
            result['Format'] = self.format

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Category') is not None:
            self.category = m.get('Category')

        if m.get('FileId') is not None:
            self.file_id = m.get('FileId')

        if m.get('Format') is not None:
            self.format = m.get('Format')

        return self

