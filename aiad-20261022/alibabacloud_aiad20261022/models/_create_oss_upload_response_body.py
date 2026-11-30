# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateOssUploadResponseBody(DaraModel):
    def __init__(
        self,
        access_key_id: str = None,
        access_key_secret: str = None,
        bucket: str = None,
        endpoint: str = None,
        expiration: str = None,
        object_key: str = None,
        preview_url: str = None,
        region: str = None,
        request_id: str = None,
        security_token: str = None,
        success: bool = None,
        upload_record_id: str = None,
    ):
        # 本次上传专用 STS 临时 AccessKeyId；不得记录到日志。
        self.access_key_id = access_key_id
        # 本次上传专用 STS 临时密钥；不得持久化或记录到日志。
        self.access_key_secret = access_key_secret
        # 本次上传目标 Bucket；调用方使用签发结果，不自行指定。
        self.bucket = bucket
        # 本次上传目标 OSS Endpoint。
        self.endpoint = endpoint
        # 临时上传凭证过期时间。
        self.expiration = expiration
        # 本次上传目标对象键。
        self.object_key = object_key
        # 预览临时地址，可能为空。
        self.preview_url = preview_url
        # 临时凭证附带的区域，可能为空。
        self.region = region
        # 本次请求标识。
        # 
        # This parameter is required.
        self.request_id = request_id
        # 本次上传专用 STS SecurityToken。
        self.security_token = security_token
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
        if self.access_key_id is not None:
            result['AccessKeyId'] = self.access_key_id

        if self.access_key_secret is not None:
            result['AccessKeySecret'] = self.access_key_secret

        if self.bucket is not None:
            result['Bucket'] = self.bucket

        if self.endpoint is not None:
            result['Endpoint'] = self.endpoint

        if self.expiration is not None:
            result['Expiration'] = self.expiration

        if self.object_key is not None:
            result['ObjectKey'] = self.object_key

        if self.preview_url is not None:
            result['PreviewUrl'] = self.preview_url

        if self.region is not None:
            result['Region'] = self.region

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        if self.success is not None:
            result['Success'] = self.success

        if self.upload_record_id is not None:
            result['UploadRecordId'] = self.upload_record_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessKeyId') is not None:
            self.access_key_id = m.get('AccessKeyId')

        if m.get('AccessKeySecret') is not None:
            self.access_key_secret = m.get('AccessKeySecret')

        if m.get('Bucket') is not None:
            self.bucket = m.get('Bucket')

        if m.get('Endpoint') is not None:
            self.endpoint = m.get('Endpoint')

        if m.get('Expiration') is not None:
            self.expiration = m.get('Expiration')

        if m.get('ObjectKey') is not None:
            self.object_key = m.get('ObjectKey')

        if m.get('PreviewUrl') is not None:
            self.preview_url = m.get('PreviewUrl')

        if m.get('Region') is not None:
            self.region = m.get('Region')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('UploadRecordId') is not None:
            self.upload_record_id = m.get('UploadRecordId')

        return self

