# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from darabonba.model import DaraModel

class UpdateUdfArtifactHeaders(DaraModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        workspace: str = None,
    ):
        self.common_headers = common_headers
        # The workspace ID. You can view the ID by choosing More > Workspace Details for the target workspace in the Realtime Compute for Apache Flink console, or by calling the ListEditableNamespace operation to query the project namespaces where you have edit permissions. The returned WorkspaceId is the workspace ID.
        # 
        # This parameter is required.
        self.workspace = workspace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

