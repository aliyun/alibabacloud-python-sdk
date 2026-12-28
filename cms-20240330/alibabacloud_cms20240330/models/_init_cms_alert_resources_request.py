# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class InitCmsAlertResourcesRequest(DaraModel):
    def __init__(
        self,
        workspace: str = None,
    ):
        # The name of the workspace for which to initialize alert resources. Only English letters, digits, periods (`.`), underscores (`_`), and hyphens (`-`) are supported. If this parameter is omitted, the service searches for an existing default workspace within the scope of the requested region.
        self.workspace = workspace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

