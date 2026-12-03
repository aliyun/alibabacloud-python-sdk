# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_ats20261111 import models as main_models
from darabonba.model import DaraModel

class CreateUploadResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.CreateUploadResponseBodyData = None,
        request_id: str = None,
    ):
        # 本次操作返回的业务数据，字段含义见下级参数。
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
            temp_model = main_models.CreateUploadResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class CreateUploadResponseBodyData(DaraModel):
    def __init__(
        self,
        expected_sha_256: str = None,
        expires_at: str = None,
        form_fields: Dict[str, str] = None,
        headers: Dict[str, str] = None,
        method: str = None,
        purpose: str = None,
        required_size_bytes: int = None,
        upload_id: str = None,
        url: str = None,
    ):
        # 客户端期望的文件 SHA-256 摘要，用于上传校验。
        self.expected_sha_256 = expected_sha_256
        # 过期时刻，示例使用 ISO 8601 格式。
        self.expires_at = expires_at
        # 表单字段。
        self.form_fields = form_fields
        # 业务响应的 HTTP 头，例如 Content-Type。
        self.headers = headers
        # 方式。
        self.method = method
        # 用途。
        self.purpose = purpose
        # 上传授权要求的文件大小，单位为字节。
        self.required_size_bytes = required_size_bytes
        # 上传 ID。
        self.upload_id = upload_id
        # 访问资源的 URL。
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.expected_sha_256 is not None:
            result['ExpectedSha256'] = self.expected_sha_256

        if self.expires_at is not None:
            result['ExpiresAt'] = self.expires_at

        if self.form_fields is not None:
            result['FormFields'] = self.form_fields

        if self.headers is not None:
            result['Headers'] = self.headers

        if self.method is not None:
            result['Method'] = self.method

        if self.purpose is not None:
            result['Purpose'] = self.purpose

        if self.required_size_bytes is not None:
            result['RequiredSizeBytes'] = self.required_size_bytes

        if self.upload_id is not None:
            result['UploadId'] = self.upload_id

        if self.url is not None:
            result['Url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ExpectedSha256') is not None:
            self.expected_sha_256 = m.get('ExpectedSha256')

        if m.get('ExpiresAt') is not None:
            self.expires_at = m.get('ExpiresAt')

        if m.get('FormFields') is not None:
            self.form_fields = m.get('FormFields')

        if m.get('Headers') is not None:
            self.headers = m.get('Headers')

        if m.get('Method') is not None:
            self.method = m.get('Method')

        if m.get('Purpose') is not None:
            self.purpose = m.get('Purpose')

        if m.get('RequiredSizeBytes') is not None:
            self.required_size_bytes = m.get('RequiredSizeBytes')

        if m.get('UploadId') is not None:
            self.upload_id = m.get('UploadId')

        if m.get('Url') is not None:
            self.url = m.get('Url')

        return self

