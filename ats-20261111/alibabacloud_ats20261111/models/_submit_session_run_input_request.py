# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ats20261111 import models as main_models
from darabonba.model import DaraModel

class SubmitSessionRunInputRequest(DaraModel):
    def __init__(
        self,
        input_id: str = None,
        knowledge_refs: List[main_models.SubmitSessionRunInputRequestKnowledgeRefs] = None,
        message: main_models.SubmitSessionRunInputRequestMessage = None,
        run_id: str = None,
        session_id: str = None,
        workspace_id: str = None,
    ):
        # 每条新补充使用新的不透明字符串，1–160 字符，首尾无空白。同一次补充重试时沿用原值，支持 msg-UUID。含 U+0000–U+001F、U+007F 控制字符或会触发脱敏的凭证内容时返回 InvalidParameter。
        # 
        # This parameter is required.
        self.input_id = input_id
        # 最多 10 项。每项传 KnowledgeBaseId，另从 FileId 或 DirectoryPath 中恰选一项。
        self.knowledge_refs = knowledge_refs
        # 本次补充消息，只传用户输入的 Text。
        # 
        # This parameter is required.
        self.message = message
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
        if self.knowledge_refs:
            for v1 in self.knowledge_refs:
                 if v1:
                    v1.validate()
        if self.message:
            self.message.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.input_id is not None:
            result['InputId'] = self.input_id

        result['KnowledgeRefs'] = []
        if self.knowledge_refs is not None:
            for k1 in self.knowledge_refs:
                result['KnowledgeRefs'].append(k1.to_map() if k1 else None)

        if self.message is not None:
            result['Message'] = self.message.to_map()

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

        self.knowledge_refs = []
        if m.get('KnowledgeRefs') is not None:
            for k1 in m.get('KnowledgeRefs'):
                temp_model = main_models.SubmitSessionRunInputRequestKnowledgeRefs()
                self.knowledge_refs.append(temp_model.from_map(k1))

        if m.get('Message') is not None:
            temp_model = main_models.SubmitSessionRunInputRequestMessage()
            self.message = temp_model.from_map(m.get('Message'))

        if m.get('RunId') is not None:
            self.run_id = m.get('RunId')

        if m.get('SessionId') is not None:
            self.session_id = m.get('SessionId')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

class SubmitSessionRunInputRequestMessage(DaraModel):
    def __init__(
        self,
        text: str = None,
    ):
        # 用户的非空白补充内容，最多 200000 个字符，并受当前部署输入上限约束。
        # 
        # This parameter is required.
        self.text = text

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.text is not None:
            result['Text'] = self.text

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Text') is not None:
            self.text = m.get('Text')

        return self

class SubmitSessionRunInputRequestKnowledgeRefs(DaraModel):
    def __init__(
        self,
        directory_path: str = None,
        file_id: str = None,
        knowledge_base_id: str = None,
    ):
        # 相对于知识库根目录的路径。
        self.directory_path = directory_path
        # 文件 ID。
        self.file_id = file_id
        # 知识库 ID。
        # 
        # This parameter is required.
        self.knowledge_base_id = knowledge_base_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.directory_path is not None:
            result['DirectoryPath'] = self.directory_path

        if self.file_id is not None:
            result['FileId'] = self.file_id

        if self.knowledge_base_id is not None:
            result['KnowledgeBaseId'] = self.knowledge_base_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DirectoryPath') is not None:
            self.directory_path = m.get('DirectoryPath')

        if m.get('FileId') is not None:
            self.file_id = m.get('FileId')

        if m.get('KnowledgeBaseId') is not None:
            self.knowledge_base_id = m.get('KnowledgeBaseId')

        return self

