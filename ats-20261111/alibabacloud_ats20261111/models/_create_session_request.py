# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateSessionRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        model_tier: str = None,
        thinking_option: str = None,
        title: str = None,
        workspace_id: str = None,
    ):
        # 调用方为每次新建生成的幂等标识，1–128 个字符，禁止 U+0000–U+001F 和 U+007F。同一次创建重试须沿用。
        # 
        # This parameter is required.
        self.client_token = client_token
        # 会话的新任务使用的模型档位。省略时采用当前部署的默认档位。
        self.model_tier = model_tier
        # 模型档位下的思考选项。省略时采用该档默认值，可用组合由当前部署决定。
        self.thinking_option = thinking_option
        # 用户输入的非空白会话标题。创建时省略则采用默认标题。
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
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.model_tier is not None:
            result['ModelTier'] = self.model_tier

        if self.thinking_option is not None:
            result['ThinkingOption'] = self.thinking_option

        if self.title is not None:
            result['Title'] = self.title

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('ModelTier') is not None:
            self.model_tier = m.get('ModelTier')

        if m.get('ThinkingOption') is not None:
            self.thinking_option = m.get('ThinkingOption')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

