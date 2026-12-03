# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateSessionRequest(DaraModel):
    def __init__(
        self,
        archived: bool = None,
        expected_lifecycle_etag: str = None,
        session_id: str = None,
        title: str = None,
        workspace_id: str = None,
    ):
        # true 归档，false 取消归档。与 Title 恰选一项，须携带 ExpectedLifecycleETag。
        self.archived = archived
        # GetSession、ListSessions 或最近一次写入返回的 LifecycleETag（含双引号）。传 Archived 时必填，仅改 Title 时省略。
        self.expected_lifecycle_etag = expected_lifecycle_etag
        # CreateSession 返回的 Data.SessionId。
        # 
        # This parameter is required.
        self.session_id = session_id
        # 新标题，1–40 个可读字符，与 Archived 恰选一项。
        self.title = title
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
        if self.archived is not None:
            result['Archived'] = self.archived

        if self.expected_lifecycle_etag is not None:
            result['ExpectedLifecycleETag'] = self.expected_lifecycle_etag

        if self.session_id is not None:
            result['SessionId'] = self.session_id

        if self.title is not None:
            result['Title'] = self.title

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Archived') is not None:
            self.archived = m.get('Archived')

        if m.get('ExpectedLifecycleETag') is not None:
            self.expected_lifecycle_etag = m.get('ExpectedLifecycleETag')

        if m.get('SessionId') is not None:
            self.session_id = m.get('SessionId')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

