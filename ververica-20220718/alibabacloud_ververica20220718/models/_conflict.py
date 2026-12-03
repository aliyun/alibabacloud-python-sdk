# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class Conflict(DaraModel):
    def __init__(
        self,
        conflict_content: str = None,
        path: str = None,
    ):
        # The content of the conflict file.
        self.conflict_content = conflict_content
        # The path of the conflict file.
        self.path = path

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.conflict_content is not None:
            result['conflictContent'] = self.conflict_content

        if self.path is not None:
            result['path'] = self.path

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('conflictContent') is not None:
            self.conflict_content = m.get('conflictContent')

        if m.get('path') is not None:
            self.path = m.get('path')

        return self

