# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class InitializeSyntheticsResourcesRequest(DaraModel):
    def __init__(
        self,
        workspace: str = None,
        workspace_region: str = None,
    ):
        # The name of the CloudMonitor 2.0 workspace where you want to initialize the synthetic monitoring resources.
        self.workspace = workspace
        # The ID of the Alibaba Cloud region where the destination workspace resides.
        self.workspace_region = workspace_region

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.workspace is not None:
            result['workspace'] = self.workspace

        if self.workspace_region is not None:
            result['workspaceRegion'] = self.workspace_region

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        if m.get('workspaceRegion') is not None:
            self.workspace_region = m.get('workspaceRegion')

        return self

