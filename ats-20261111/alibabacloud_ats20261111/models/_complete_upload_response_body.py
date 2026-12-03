# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_ats20261111 import models as main_models
from darabonba.model import DaraModel

class CompleteUploadResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.CompleteUploadResponseBodyData = None,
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
            temp_model = main_models.CompleteUploadResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class CompleteUploadResponseBodyData(DaraModel):
    def __init__(
        self,
        actual_size_bytes: int = None,
        error: main_models.CompleteUploadResponseBodyDataError = None,
        expires_at: str = None,
        file_name: str = None,
        material_ref: main_models.CompleteUploadResponseBodyDataMaterialRef = None,
        parse_status: str = None,
        purpose: str = None,
        status: str = None,
        upload_id: str = None,
        verified_sha_256: str = None,
    ):
        # 实际文件大小，单位为字节。
        self.actual_size_bytes = actual_size_bytes
        # 错误。
        self.error = error
        # 过期时刻，示例使用 ISO 8601 格式。
        self.expires_at = expires_at
        # 文件名称。
        self.file_name = file_name
        # 材料引用。
        self.material_ref = material_ref
        # 上传文件解析任务的状态。
        self.parse_status = parse_status
        # 用途。
        self.purpose = purpose
        # 当前资源或操作的处理状态。
        self.status = status
        # 上传 ID。
        self.upload_id = upload_id
        # 服务端核验得到的文件 SHA-256 摘要。
        self.verified_sha_256 = verified_sha_256

    def validate(self):
        if self.error:
            self.error.validate()
        if self.material_ref:
            self.material_ref.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.actual_size_bytes is not None:
            result['ActualSizeBytes'] = self.actual_size_bytes

        if self.error is not None:
            result['Error'] = self.error.to_map()

        if self.expires_at is not None:
            result['ExpiresAt'] = self.expires_at

        if self.file_name is not None:
            result['FileName'] = self.file_name

        if self.material_ref is not None:
            result['MaterialRef'] = self.material_ref.to_map()

        if self.parse_status is not None:
            result['ParseStatus'] = self.parse_status

        if self.purpose is not None:
            result['Purpose'] = self.purpose

        if self.status is not None:
            result['Status'] = self.status

        if self.upload_id is not None:
            result['UploadId'] = self.upload_id

        if self.verified_sha_256 is not None:
            result['VerifiedSha256'] = self.verified_sha_256

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ActualSizeBytes') is not None:
            self.actual_size_bytes = m.get('ActualSizeBytes')

        if m.get('Error') is not None:
            temp_model = main_models.CompleteUploadResponseBodyDataError()
            self.error = temp_model.from_map(m.get('Error'))

        if m.get('ExpiresAt') is not None:
            self.expires_at = m.get('ExpiresAt')

        if m.get('FileName') is not None:
            self.file_name = m.get('FileName')

        if m.get('MaterialRef') is not None:
            temp_model = main_models.CompleteUploadResponseBodyDataMaterialRef()
            self.material_ref = temp_model.from_map(m.get('MaterialRef'))

        if m.get('ParseStatus') is not None:
            self.parse_status = m.get('ParseStatus')

        if m.get('Purpose') is not None:
            self.purpose = m.get('Purpose')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('UploadId') is not None:
            self.upload_id = m.get('UploadId')

        if m.get('VerifiedSha256') is not None:
            self.verified_sha_256 = m.get('VerifiedSha256')

        return self

class CompleteUploadResponseBodyDataMaterialRef(DaraModel):
    def __init__(
        self,
        sha_256: str = None,
        size_bytes: int = None,
        upload_id: str = None,
    ):
        # 文件内容的 SHA-256 摘要，使用十六进制字符串表示。
        self.sha_256 = sha_256
        # 内容大小，单位为字节。
        self.size_bytes = size_bytes
        # 上传 ID。
        self.upload_id = upload_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.sha_256 is not None:
            result['Sha256'] = self.sha_256

        if self.size_bytes is not None:
            result['SizeBytes'] = self.size_bytes

        if self.upload_id is not None:
            result['UploadId'] = self.upload_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Sha256') is not None:
            self.sha_256 = m.get('Sha256')

        if m.get('SizeBytes') is not None:
            self.size_bytes = m.get('SizeBytes')

        if m.get('UploadId') is not None:
            self.upload_id = m.get('UploadId')

        return self

class CompleteUploadResponseBodyDataError(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
    ):
        # 代码。
        self.code = code
        # 消息。
        self.message = message

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.message is not None:
            result['Message'] = self.message

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        return self

