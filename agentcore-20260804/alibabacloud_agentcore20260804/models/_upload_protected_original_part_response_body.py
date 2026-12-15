# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class UploadProtectedOriginalPartResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.UploadProtectedOriginalPartResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # 请求成功时返回 SUCCESS，失败时返回对应的错误码。
        self.code = code
        # 只确认本片已保存。全部分片上传后再提交原件。
        self.data = data
        # 本次请求返回的 HTTP 状态码。
        self.http_status_code = http_status_code
        # 请求的处理结果。请求失败时，可结合 code 查看原因。
        self.message = message
        # 本次请求的唯一标识。排查问题时，请提供此 ID。
        self.request_id = request_id
        # 返回 true 表示当前分片已保存。全部分片上传成功后，请调用 CompleteProtectedOriginalUpload 合并原件。
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.http_status_code is not None:
            result['httpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.success is not None:
            result['success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('data') is not None:
            temp_model = main_models.UploadProtectedOriginalPartResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('httpStatusCode') is not None:
            self.http_status_code = m.get('httpStatusCode')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        return self

class UploadProtectedOriginalPartResponseBodyData(DaraModel):
    def __init__(
        self,
        file_sha_256: str = None,
        file_size: int = None,
        part_count: int = None,
        part_number: int = None,
        part_sha_256: str = None,
    ):
        # 完整文件原始字节的 SHA-256，64 位小写十六进制。
        self.file_sha_256 = file_sha_256
        # 解码后的总字节数，范围为 1 至 52428800。
        self.file_size = file_size
        # 按 4 MiB 计算，末片可以更小。
        self.part_count = part_count
        # 从 1 开始，最多 13 片。
        self.part_number = part_number
        # 本片原始字节的 SHA-256，64 位小写十六进制。
        self.part_sha_256 = part_sha_256

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.file_sha_256 is not None:
            result['fileSha256'] = self.file_sha_256

        if self.file_size is not None:
            result['fileSize'] = self.file_size

        if self.part_count is not None:
            result['partCount'] = self.part_count

        if self.part_number is not None:
            result['partNumber'] = self.part_number

        if self.part_sha_256 is not None:
            result['partSha256'] = self.part_sha_256

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fileSha256') is not None:
            self.file_sha_256 = m.get('fileSha256')

        if m.get('fileSize') is not None:
            self.file_size = m.get('fileSize')

        if m.get('partCount') is not None:
            self.part_count = m.get('partCount')

        if m.get('partNumber') is not None:
            self.part_number = m.get('partNumber')

        if m.get('partSha256') is not None:
            self.part_sha_256 = m.get('partSha256')

        return self

