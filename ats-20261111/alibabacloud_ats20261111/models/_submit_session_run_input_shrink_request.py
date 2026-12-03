# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitSessionRunInputShrinkRequest(DaraModel):
    def __init__(
        self,
        input_id: str = None,
        knowledge_refs_shrink: str = None,
        message_shrink: str = None,
        run_id: str = None,
        session_id: str = None,
        workspace_id: str = None,
    ):
        # 每条新补充使用新的不透明字符串，1–160 字符，首尾无空白。同一次补充重试时沿用原值，支持 msg-UUID。含 U+0000–U+001F、U+007F 控制字符或会触发脱敏的凭证内容时返回 InvalidParameter。
        # 
        # This parameter is required.
        self.input_id = input_id
        # 最多 10 项。每项传 KnowledgeBaseId，另从 FileId 或 DirectoryPath 中恰选一项。
        self.knowledge_refs_shrink = knowledge_refs_shrink
        # 本次补充消息，只传用户输入的 Text。
        # 
        # This parameter is required.
        self.message_shrink = message_shrink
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
        if self.input_id is not None:
            result['InputId'] = self.input_id

        if self.knowledge_refs_shrink is not None:
            result['KnowledgeRefs'] = self.knowledge_refs_shrink

        if self.message_shrink is not None:
            result['Message'] = self.message_shrink

        if self.run_id is not None:
            result['RunId'] = self.run_id

        if self.session_id is not None:
            result['SessionId'] = self.session_id

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InputId') is not None:
            self.input_id = m.get('InputId')

        if m.get('KnowledgeRefs') is not None:
            self.knowledge_refs_shrink = m.get('KnowledgeRefs')

        if m.get('Message') is not None:
            self.message_shrink = m.get('Message')

        if m.get('RunId') is not None:
            self.run_id = m.get('RunId')

        if m.get('SessionId') is not None:
            self.session_id = m.get('SessionId')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

