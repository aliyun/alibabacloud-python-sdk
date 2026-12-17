# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateTransformerSortIdRequest(DaraModel):
    def __init__(
        self,
        sort_id: int = None,
        workspace: str = None,
    ):
        # The execution sort order.
        self.sort_id = sort_id
        # The name of the workspace.
        self.workspace = workspace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.sort_id is not None:
            result['sortId'] = self.sort_id

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('sortId') is not None:
            self.sort_id = m.get('sortId')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

