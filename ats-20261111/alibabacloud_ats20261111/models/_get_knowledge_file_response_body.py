# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_ats20261111 import models as main_models
from darabonba.model import DaraModel

class GetKnowledgeFileResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetKnowledgeFileResponseBodyData = None,
        request_id: str = None,
    ):
        # 本次操作返回的业务数据，字段含义见下级参数。
        # 
        # This parameter is required.
        self.data = data
        # 请求的唯一标识，可用于定位本次调用。
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.GetKnowledgeFileResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetKnowledgeFileResponseBodyData(DaraModel):
    def __init__(
        self,
        digest: str = None,
        file_id: str = None,
        knowledge_base_id: str = None,
        name: str = None,
        parse_status: str = None,
        relative_path: str = None,
        size_bytes: int = None,
        status: str = None,
    ):
        # 引用内容的摘要，用于核对所引用的版本。
        self.digest = digest
        # 文件 ID。
        # 
        # This parameter is required.
        self.file_id = file_id
        # 知识库 ID。
        # 
        # This parameter is required.
        self.knowledge_base_id = knowledge_base_id
        # 名称。
        # 
        # This parameter is required.
        self.name = name
        # 上传文件解析任务的状态。
        self.parse_status = parse_status
        # 相对路径。
        # 
        # This parameter is required.
        self.relative_path = relative_path
        # 内容大小，单位为字节。
        # 
        # This parameter is required.
        self.size_bytes = size_bytes
        # 当前资源或操作的处理状态。
        # 
        # This parameter is required.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.digest is not None:
            result['Digest'] = self.digest

        if self.file_id is not None:
            result['FileId'] = self.file_id

        if self.knowledge_base_id is not None:
            result['KnowledgeBaseId'] = self.knowledge_base_id

        if self.name is not None:
            result['Name'] = self.name

        if self.parse_status is not None:
            result['ParseStatus'] = self.parse_status

        if self.relative_path is not None:
            result['RelativePath'] = self.relative_path

        if self.size_bytes is not None:
            result['SizeBytes'] = self.size_bytes

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Digest') is not None:
            self.digest = m.get('Digest')

        if m.get('FileId') is not None:
            self.file_id = m.get('FileId')

        if m.get('KnowledgeBaseId') is not None:
            self.knowledge_base_id = m.get('KnowledgeBaseId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('ParseStatus') is not None:
            self.parse_status = m.get('ParseStatus')

        if m.get('RelativePath') is not None:
            self.relative_path = m.get('RelativePath')

        if m.get('SizeBytes') is not None:
            self.size_bytes = m.get('SizeBytes')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

