# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class DownloadProtectedOriginalResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.DownloadProtectedOriginalResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The business status code. SUCCESS is returned if the request succeeds, and the corresponding error code is returned if the request fails.
        self.code = code
        # The bytes unsealed after the current authentication. The original file response must not be cached.
        self.data = data
        # The HTTP status code returned for the request.
        self.http_status_code = http_status_code
        # The processing result of the request. If the request fails, you can check the cause by using the code.
        self.message = message
        # The unique identifier of the request. Provide this ID when you troubleshoot issues.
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
            temp_model = main_models.DownloadProtectedOriginalResponseBodyData()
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

class DownloadProtectedOriginalResponseBodyData(DaraModel):
    def __init__(
        self,
        asset_id: str = None,
        content_base_64: str = None,
        file_name: str = None,
    ):
        # The ID of the asset read in the current request.
        self.asset_id = asset_id
        # The standard Base64 encoding of the raw bytes of the original file.
        self.content_base_64 = content_base_64
        # The file name to be used by the caller when saving the file.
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

        if self.content_base_64 is not None:
            result['contentBase64'] = self.content_base_64

        if self.file_name is not None:
            result['fileName'] = self.file_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('assetId') is not None:
            self.asset_id = m.get('assetId')

        if m.get('contentBase64') is not None:
            self.content_base_64 = m.get('contentBase64')

        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')

        return self

