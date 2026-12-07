# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class GetAssetDownloadUrlResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.GetAssetDownloadUrlResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The stable result code.
        self.code = code
        # The time-limited presigned GET URL and file information for the published original file. A status conflict is returned if no published result is available.
        self.data = data
        # The actual HTTP status code.
        self.http_status_code = http_status_code
        # The description of the data masking result.
        self.message = message
        # The request tracking ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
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
            temp_model = main_models.GetAssetDownloadUrlResponseBodyData()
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

class GetAssetDownloadUrlResponseBodyData(DaraModel):
    def __init__(
        self,
        asset_id: str = None,
        content_type: str = None,
        download_url: str = None,
        expires_at: str = None,
        file_name: str = None,
    ):
        # The ID of the target asset to download.
        self.asset_id = asset_id
        # The MIME type of the published original file.
        self.content_type = content_type
        # The short-term presigned GET URL authorized only for downloading the published original object. A unified OSS public endpoint is used. Long-term credentials are not returned, and the URL is not recorded in common logs.
        self.download_url = download_url
        # The expiration time in ISO 8601 UTC format.
        self.expires_at = expires_at
        # The file name of the published original file.
        self.file_name = file_name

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

        if self.download_url is not None:
            result['downloadUrl'] = self.download_url

        if self.expires_at is not None:
            result['expiresAt'] = self.expires_at

        if self.file_name is not None:
            result['fileName'] = self.file_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('assetId') is not None:
            self.asset_id = m.get('assetId')

        if m.get('contentType') is not None:
            self.content_type = m.get('contentType')

        if m.get('downloadUrl') is not None:
            self.download_url = m.get('downloadUrl')

        if m.get('expiresAt') is not None:
            self.expires_at = m.get('expiresAt')

        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')

        return self

