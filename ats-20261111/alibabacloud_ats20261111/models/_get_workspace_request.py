# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetWorkspaceRequest(DaraModel):
    def __init__(
        self,
        refresh_runtime: bool = None,
        workspace_id: str = None,
    ):
        # 是否向云端重新核验运行环境状态。
        self.refresh_runtime = refresh_runtime
        # 工作空间 ID。使用目标工作空间的标识，可从 ListWorkspaces 的返回结果获取。
        # 
        # This parameter is required.
        self.workspace_id = workspace_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.refresh_runtime is not None:
            result['RefreshRuntime'] = self.refresh_runtime

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RefreshRuntime') is not None:
            self.refresh_runtime = m.get('RefreshRuntime')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

