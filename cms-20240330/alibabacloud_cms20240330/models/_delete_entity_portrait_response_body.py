# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteEntityPortraitResponseBody(DaraModel):
    def __init__(
        self,
        deleted: bool = None,
        dimension: str = None,
        workspace: str = None,
    ):
        # Indicates whether the document is deleted.
        self.deleted = deleted
        # The cognitive dimension identifier.
        self.dimension = dimension
        # The workspace.
        self.workspace = workspace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.deleted is not None:
            result['deleted'] = self.deleted

        if self.dimension is not None:
            result['dimension'] = self.dimension

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('deleted') is not None:
            self.deleted = m.get('deleted')

        if m.get('dimension') is not None:
            self.dimension = m.get('dimension')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

