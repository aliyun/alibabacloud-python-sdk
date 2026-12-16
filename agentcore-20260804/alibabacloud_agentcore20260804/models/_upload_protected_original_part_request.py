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
        # Each part is 4 MiB in size, except for the last part, which can be smaller than 4 MiB. Parts with the same asset ID and file checksum can be uploaded out of order and retried.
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
        # The standard Base64-encoded string of the raw bytes of the current part.
        # 
        # This parameter is required.
        self.content_base_64 = content_base_64
        # The SHA-256 hash of the raw bytes of the complete file, represented as a 64-character lowercase hexadecimal string.
        # 
        # This parameter is required.
        self.file_sha_256 = file_sha_256
        # The total number of bytes after decoding. Valid values: 1 to 52428800.
        # 
        # This parameter is required.
        self.file_size = file_size
        # The sequence number of the part, starting from 1. A maximum of 13 parts are supported.
        # 
        # This parameter is required.
        self.part_number = part_number
        # The SHA-256 hash of the raw bytes of the current part, represented as a 64-character lowercase hexadecimal string.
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

