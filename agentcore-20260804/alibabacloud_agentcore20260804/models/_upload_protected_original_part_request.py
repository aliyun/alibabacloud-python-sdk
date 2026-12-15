# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class UploadProtectedOriginalPartRequest(DaraModel):
    def __init__(
        self,
        body: main_models.UploadProtectedOriginalPartRequestBody = None,
    ):
        # 每片 4 MiB，末片可小于 4 MiB。同一资产 ID 和文件校验值可以乱序上传和重试。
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
            temp_model = main_models.UploadProtectedOriginalPartRequestBody()
            self.body = temp_model.from_map(m.get('body'))

        return self

class UploadProtectedOriginalPartRequestBody(DaraModel):
    def __init__(
        self,
        content_base_64: str = None,
        file_sha_256: str = None,
        file_size: int = None,
        part_number: int = None,
        part_sha_256: str = None,
    ):
        # 当前分片原始字节的标准 Base64 编码。
        # 
        # This parameter is required.
        self.content_base_64 = content_base_64
        # 完整文件原始字节的 SHA-256，64 位小写十六进制。
        # 
        # This parameter is required.
        self.file_sha_256 = file_sha_256
        # 解码后的总字节数，范围为 1 至 52428800。
        # 
        # This parameter is required.
        self.file_size = file_size
        # 从 1 开始，最多 13 片。
        # 
        # This parameter is required.
        self.part_number = part_number
        # 本片原始字节的 SHA-256，64 位小写十六进制。
        # 
        # This parameter is required.
        self.part_sha_256 = part_sha_256

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content_base_64 is not None:
            result['contentBase64'] = self.content_base_64

        if self.file_sha_256 is not None:
            result['fileSha256'] = self.file_sha_256

        if self.file_size is not None:
            result['fileSize'] = self.file_size

        if self.part_number is not None:
            result['partNumber'] = self.part_number

        if self.part_sha_256 is not None:
            result['partSha256'] = self.part_sha_256

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('contentBase64') is not None:
            self.content_base_64 = m.get('contentBase64')

        if m.get('fileSha256') is not None:
            self.file_sha_256 = m.get('fileSha256')

        if m.get('fileSize') is not None:
            self.file_size = m.get('fileSize')

        if m.get('partNumber') is not None:
            self.part_number = m.get('partNumber')

        if m.get('partSha256') is not None:
            self.part_sha_256 = m.get('partSha256')

        return self

