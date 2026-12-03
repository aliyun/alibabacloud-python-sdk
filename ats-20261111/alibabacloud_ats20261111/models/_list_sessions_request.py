# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListSessionsRequest(DaraModel):
    def __init__(
        self,
        archived: bool = None,
        keyword: str = None,
        max_results: int = None,
        next_token: str = None,
        workspace_id: str = None,
    ):
        # false 列出未归档会话。true 列出归档会话。后续页沿用原筛选条件。
        self.archived = archived
        # 按用户提供的标题关键字筛选，最多 255 个字符。
        self.keyword = keyword
        # 调用方希望读取的单页条数，1–100，默认为 20。
        self.max_results = max_results
        # 上一页返回的不透明游标。首页省略，翻页时原样传回。
        self.next_token = next_token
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

        if self.keyword is not None:
            result['Keyword'] = self.keyword

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Archived') is not None:
            self.archived = m.get('Archived')

        if m.get('Keyword') is not None:
            self.keyword = m.get('Keyword')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

