# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ConfirmUploadResponseBody(DaraModel):
    def __init__(
        self,
        bucket: str = None,
        endpoint: str = None,
        file_size: int = None,
        media_id: str = None,
        object_key: str = None,
        request_id: str = None,
        status: str = None,
        success: bool = None,
        upload_record_id: str = None,
    ):
        # 本次上传目标 Bucket；调用方使用签发结果，不自行指定。
        self.bucket = bucket
        # 本次上传目标 OSS Endpoint。
        self.endpoint = endpoint
        # 文件大小，字节。
        self.file_size = file_size
        # 媒资业务 ID。
        self.media_id = media_id
        # 本次上传目标对象键。
        self.object_key = object_key
        # 本次请求标识。
        # 
        # This parameter is required.
        self.request_id = request_id
        # 状态；不同模块的枚举见状态说明。
        self.status = status
        # POP 成功响应固定为 true；由 PopResponseAdvice 在 DTO 外补充。
        # 
        # This parameter is required.
        self.success = success
        # 上传记录业务句柄；值是服务端返回的字符串，不是自增主键。
        self.upload_record_id = upload_record_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bucket is not None:
            result['Bucket'] = self.bucket

        if self.endpoint is not None:
            result['Endpoint'] = self.endpoint

        if self.file_size is not None:
            result['FileSize'] = self.file_size

        if self.media_id is not None:
            result['MediaId'] = self.media_id

        if self.object_key is not None:
            result['ObjectKey'] = self.object_key

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.status is not None:
            result['Status'] = self.status

        if self.success is not None:
            result['Success'] = self.success

        if self.upload_record_id is not None:
            result['UploadRecordId'] = self.upload_record_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Bucket') is not None:
            self.bucket = m.get('Bucket')

        if m.get('Endpoint') is not None:
            self.endpoint = m.get('Endpoint')

        if m.get('FileSize') is not None:
            self.file_size = m.get('FileSize')

        if m.get('MediaId') is not None:
            self.media_id = m.get('MediaId')

        if m.get('ObjectKey') is not None:
            self.object_key = m.get('ObjectKey')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('UploadRecordId') is not None:
            self.upload_record_id = m.get('UploadRecordId')

        return self

