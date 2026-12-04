# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class WriteEntityPortraitResponseBody(DaraModel):
    def __init__(
        self,
        dimension: str = None,
        kind: str = None,
        workspace: str = None,
    ):
        # The cognitive dimension identifier.
        self.dimension = dimension
        # The material type.
        self.kind = kind
        # The workspace.
        self.workspace = workspace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dimension is not None:
            result['dimension'] = self.dimension

        if self.kind is not None:
            result['kind'] = self.kind

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('dimension') is not None:
            self.dimension = m.get('dimension')

        if m.get('kind') is not None:
            self.kind = m.get('kind')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

