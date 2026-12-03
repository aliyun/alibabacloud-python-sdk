# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CancelSessionRunRequest(DaraModel):
    def __init__(
        self,
        run_id: str = None,
        session_id: str = None,
        workspace_id: str = None,
    ):
        # 调用方为一轮生成并保存的 UUID。按该轮查询、取消或重试时复用。
        # 
        # This parameter is required.
        self.run_id = run_id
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
        if self.run_id is not None:
            result['RunId'] = self.run_id

        if self.session_id is not None:
            result['SessionId'] = self.session_id

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RunId') is not None:
            self.run_id = m.get('RunId')

        if m.get('SessionId') is not None:
            self.session_id = m.get('SessionId')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

