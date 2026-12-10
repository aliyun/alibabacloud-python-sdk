# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetSessionRunEventStreamRequest(DaraModel):
    def __init__(
        self,
        after_sequence: str = None,
        run_id: str = None,
        session_id: str = None,
        workspace_id: str = None,
    ):
        # 最后成功消费的数据帧 Sequence。省略或 "-1" 表示从本轮开头读。仅接受 "-1" 或无前导零的非负十进制整数字符串，最大 9007199254740991。序号属于会话，严格返回该轮中大于游标的公开帧。游标早于本轮时从本轮首帧读，超过 RequestedRun.LastSequence 时返回 InvalidParameter。请求的历史已超出保留范围时返回 EventCursorExpired，请用 GetSession 恢复。
        self.after_sequence = after_sequence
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
        if self.after_sequence is not None:
            result['AfterSequence'] = self.after_sequence

        if self.run_id is not None:
            result['RunId'] = self.run_id

        if self.session_id is not None:
            result['SessionId'] = self.session_id

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AfterSequence') is not None:
            self.after_sequence = m.get('AfterSequence')

        if m.get('RunId') is not None:
            self.run_id = m.get('RunId')

        if m.get('SessionId') is not None:
            self.session_id = m.get('SessionId')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

