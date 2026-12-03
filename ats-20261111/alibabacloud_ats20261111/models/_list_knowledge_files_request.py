# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListKnowledgeFilesRequest(DaraModel):
    def __init__(
        self,
        directory_path: str = None,
        keyword: str = None,
        knowledge_base_id: str = None,
        max_results: int = None,
        next_token: str = None,
        workspace_id: str = None,
    ):
        # 目录路径
        self.directory_path = directory_path
        # 关键词
        self.keyword = keyword
        # 领域返回的不透明标识
        # 
        # This parameter is required.
        self.knowledge_base_id = knowledge_base_id
        # 每页条数
        self.max_results = max_results
        # 服务端生成的分页游标
        self.next_token = next_token
        # UUID 标识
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
        if self.directory_path is not None:
            result['DirectoryPath'] = self.directory_path

        if self.keyword is not None:
            result['Keyword'] = self.keyword

        if self.knowledge_base_id is not None:
            result['KnowledgeBaseId'] = self.knowledge_base_id

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DirectoryPath') is not None:
            self.directory_path = m.get('DirectoryPath')

        if m.get('Keyword') is not None:
            self.keyword = m.get('Keyword')

        if m.get('KnowledgeBaseId') is not None:
            self.knowledge_base_id = m.get('KnowledgeBaseId')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

