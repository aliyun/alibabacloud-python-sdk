# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListTestObjectsRequest(DaraModel):
    def __init__(
        self,
        keyword: str = None,
        max_results: int = None,
        next_token: str = None,
        object_type: str = None,
        ref_type: str = None,
        workspace_id: str = None,
    ):
        # 关键词。
        self.keyword = keyword
        # 单页最多返回的记录数。
        self.max_results = max_results
        # 分页令牌。继续查询时沿用上一页返回的值，并保持筛选条件一致。
        self.next_token = next_token
        # 测试对象所属类型，用于区分 Web 应用、服务、智能体或技能。
        self.object_type = object_type
        # 测试对象引用类型。current_object 表示当前对象，agent_snapshot 表示指定版本的智能体快照。
        self.ref_type = ref_type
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
        if self.keyword is not None:
            result['Keyword'] = self.keyword

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.object_type is not None:
            result['ObjectType'] = self.object_type

        if self.ref_type is not None:
            result['RefType'] = self.ref_type

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Keyword') is not None:
            self.keyword = m.get('Keyword')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('ObjectType') is not None:
            self.object_type = m.get('ObjectType')

        if m.get('RefType') is not None:
            self.ref_type = m.get('RefType')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

