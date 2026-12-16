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
        # The business status code. Returns SUCCESS if the request succeeds, or the corresponding error code if the request fails.
        self.code = code
        # Confirms only that the current part is saved. Submit the original file after all parts are uploaded.
        self.data = data
        # The HTTP status code returned for the request.
        self.http_status_code = http_status_code
        # The processing result of the request. If the request fails, you can check the cause based on the code.
        self.message = message
        # The unique identifier of the request. Provide this ID when you troubleshoot issues.
        self.request_id = request_id
        # Indicates whether the request is successful. A value of true indicates that the current part is saved. After all parts are uploaded, call CompleteProtectedOriginalUpload to merge the original file.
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
        # The SHA-256 hash of the raw bytes of the complete file, represented as a 64-character lowercase hexadecimal string.
        self.file_sha_256 = file_sha_256
        # The total number of bytes after decoding. Valid values: 1 to 52428800.
        self.file_size = file_size
        # The total number of parts calculated based on a size of 4 MiB per part. The last part can be smaller.
        self.part_count = part_count
        # The sequence number of the part, starting from 1. A maximum of 13 parts are supported.
        self.part_number = part_number
        # The SHA-256 hash of the raw bytes of the current part, represented as a 64-character lowercase hexadecimal string.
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

