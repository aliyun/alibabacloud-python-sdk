# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class BeginAssetUploadResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.BeginAssetUploadResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        self.code = code
        # 返回 assetId、uploadId 和当前 status。仅有效的 UPLOADING 会话返回上传地址。携带 sourceETag 复用会话且状态为 PENDING、PROCESSING 或 COMPLETED 时，无需再次上传或确认。未携带 sourceETag、使用相同 clientToken 重试并收到 PENDING 时，请重试 CompleteAssetUpload。
        self.data = data
        self.http_status_code = http_status_code
        self.message = message
        self.request_id = request_id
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
            temp_model = main_models.BeginAssetUploadResponseBodyData()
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

class BeginAssetUploadResponseBodyData(DaraModel):
    def __init__(
        self,
        asset_id: str = None,
        content_type: str = None,
        expires_at: str = None,
        headers: Dict[str, str] = None,
        status: str = None,
        upload_id: str = None,
        upload_url: str = None,
    ):
        # 本次上传所属资产的稳定 ID。
        self.asset_id = asset_id
        # 平台校验或推导后的原件 MIME 类型；返回上传签名时与 headers 中的 Content-Type 一致，上传必须原样携带。
        self.content_type = content_type
        # 上传地址的过期时间，采用 ISO 8601 格式，时区为 UTC。
        self.expires_at = expires_at
        # PUT 上传时必须原样携带的请求头，包括 Content-Type。请勿修改或省略参与签名的请求头。
        self.headers = headers
        # 当前上传或处理状态。新建会话为 UPLOADING，复用会话时返回实际状态。
        self.status = status
        # 上传会话标识。PUT 成功后，调用 CompleteAssetUpload 时须原样传入。
        self.upload_id = upload_id
        # 临时 PUT 上传地址，仅在上传会话有效且状态为 UPLOADING 时返回。请勿记录签名地址。
        self.upload_url = upload_url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asset_id is not None:
            result['assetId'] = self.asset_id

        if self.content_type is not None:
            result['contentType'] = self.content_type

        if self.expires_at is not None:
            result['expiresAt'] = self.expires_at

        if self.headers is not None:
            result['headers'] = self.headers

        if self.status is not None:
            result['status'] = self.status

        if self.upload_id is not None:
            result['uploadId'] = self.upload_id

        if self.upload_url is not None:
            result['uploadUrl'] = self.upload_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('assetId') is not None:
            self.asset_id = m.get('assetId')

        if m.get('contentType') is not None:
            self.content_type = m.get('contentType')

        if m.get('expiresAt') is not None:
            self.expires_at = m.get('expiresAt')

        if m.get('headers') is not None:
            self.headers = m.get('headers')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('uploadId') is not None:
            self.upload_id = m.get('uploadId')

        if m.get('uploadUrl') is not None:
            self.upload_url = m.get('uploadUrl')

        return self

