# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class StartSessionRunShrinkRequest(DaraModel):
    def __init__(
        self,
        message_shrink: str = None,
        resources_shrink: str = None,
        resume_shrink: str = None,
        run_id: str = None,
        session_id: str = None,
        workspace_id: str = None,
    ):
        # 与 Resume 恰选一项，携带用户本轮的新问题。
        self.message_shrink = message_shrink
        # 本轮使用的工作空间资源引用，可省略。已解析的文档或图片使用 KnowledgeRefs。
        self.resources_shrink = resources_shrink
        # 与 Message 恰选一项，依据 GetSession 或 STATE_SNAPSHOT 的 PendingInterrupt 回复，使用新的 RunId。
        self.resume_shrink = resume_shrink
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
        if self.message_shrink is not None:
            result['Message'] = self.message_shrink

        if self.resources_shrink is not None:
            result['Resources'] = self.resources_shrink

        if self.resume_shrink is not None:
            result['Resume'] = self.resume_shrink

        if self.run_id is not None:
            result['RunId'] = self.run_id

        if self.session_id is not None:
            result['SessionId'] = self.session_id

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Message') is not None:
            self.message_shrink = m.get('Message')

        if m.get('Resources') is not None:
            self.resources_shrink = m.get('Resources')

        if m.get('Resume') is not None:
            self.resume_shrink = m.get('Resume')

        if m.get('RunId') is not None:
            self.run_id = m.get('RunId')

        if m.get('SessionId') is not None:
            self.session_id = m.get('SessionId')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

