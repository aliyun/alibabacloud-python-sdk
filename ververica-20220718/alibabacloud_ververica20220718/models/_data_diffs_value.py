# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DataDiffsValue(DaraModel):
    def __init__(
        self,
        path: str = None,
        diff: str = None,
        original_content: str = None,
        changed_content: str = None,
    ):
        # The file path.
        self.path = path
        # The diff content.
        self.diff = diff
        # The original content.
        self.original_content = original_content
        # The changed content.
        self.changed_content = changed_content

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.path is not None:
            result['path'] = self.path

        if self.diff is not None:
            result['diff'] = self.diff

        if self.original_content is not None:
            result['originalContent'] = self.original_content

        if self.changed_content is not None:
            result['changedContent'] = self.changed_content

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('path') is not None:
            self.path = m.get('path')

        if m.get('diff') is not None:
            self.diff = m.get('diff')

        if m.get('originalContent') is not None:
            self.original_content = m.get('originalContent')

        if m.get('changedContent') is not None:
            self.changed_content = m.get('changedContent')

        return self

