# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class CompleteProtectedOriginalUploadRequest(DaraModel):
    def __init__(
        self,
        body: main_models.CompleteProtectedOriginalUploadRequestBody = None,
    ):
        # 使用上传分片时相同的资产 ID、文件大小和校验值。
        # 
        # This parameter is required.
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body is not None:
            result['body'] = self.body.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('body') is not None:
            temp_model = main_models.CompleteProtectedOriginalUploadRequestBody()
            self.body = temp_model.from_map(m.get('body'))

        return self

class CompleteProtectedOriginalUploadRequestBody(DaraModel):
    def __init__(
        self,
        file_name: str = None,
        file_sha_256: str = None,
        file_size: int = None,
    ):
        # 原件名称及受支持的扩展名。
        # 
        # This parameter is required.
        self.file_name = file_name
        # 完整文件原始字节的 SHA-256，64 位小写十六进制。
        # 
        # This parameter is required.
        self.file_sha_256 = file_sha_256
        # 解码后的总字节数，范围为 1 至 52428800。
        # 
        # This parameter is required.
        self.file_size = file_size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.file_name is not None:
            result['fileName'] = self.file_name

        if self.file_sha_256 is not None:
            result['fileSha256'] = self.file_sha_256

        if self.file_size is not None:
            result['fileSize'] = self.file_size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')

        if m.get('fileSha256') is not None:
            self.file_sha_256 = m.get('fileSha256')

        if m.get('fileSize') is not None:
            self.file_size = m.get('fileSize')

        return self

