# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteSessionRequest(DaraModel):
    def __init__(
        self,
        expected_lifecycle_etag: str = None,
        session_id: str = None,
        workspace_id: str = None,
    ):
        # GetSession、ListSessions 或最近一次写入返回的 LifecycleETag（含双引号）。删除时必填。
        # 
        # This parameter is required.
        self.expected_lifecycle_etag = expected_lifecycle_etag
        # CreateSession 返回的 Data.SessionId。
        # 
        # This parameter is required.
        self.session_id = session_id
        # 从授权工作空间配置或 ListWorkspaces 取得的 UUID。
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
        if self.expected_lifecycle_etag is not None:
            result['ExpectedLifecycleETag'] = self.expected_lifecycle_etag

        if self.session_id is not None:
            result['SessionId'] = self.session_id

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ExpectedLifecycleETag') is not None:
            self.expected_lifecycle_etag = m.get('ExpectedLifecycleETag')

        if m.get('SessionId') is not None:
            self.session_id = m.get('SessionId')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

