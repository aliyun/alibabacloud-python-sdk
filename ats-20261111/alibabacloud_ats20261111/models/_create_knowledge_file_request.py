# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateKnowledgeFileRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        knowledge_base_id: str = None,
        relative_path: str = None,
        upload_id: str = None,
        workspace_id: str = None,
    ):
        # 同一逻辑请求重试保持不变
        # 
        # This parameter is required.
        self.client_token = client_token
        # 领域返回的不透明标识
        # 
        # This parameter is required.
        self.knowledge_base_id = knowledge_base_id
        # 库内相对路径
        # 
        # This parameter is required.
        self.relative_path = relative_path
        # 领域返回的不透明标识
        # 
        # This parameter is required.
        self.upload_id = upload_id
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
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.knowledge_base_id is not None:
            result['KnowledgeBaseId'] = self.knowledge_base_id

        if self.relative_path is not None:
            result['RelativePath'] = self.relative_path

        if self.upload_id is not None:
            result['UploadId'] = self.upload_id

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('KnowledgeBaseId') is not None:
            self.knowledge_base_id = m.get('KnowledgeBaseId')

        if m.get('RelativePath') is not None:
            self.relative_path = m.get('RelativePath')

        if m.get('UploadId') is not None:
            self.upload_id = m.get('UploadId')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

