# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class CompleteProtectedOriginalUploadRequest(DaraModel):
    def __init__(
        self,
        body: main_models.CompleteProtectedOriginalUploadRequestBody = None,
    ):
        # The original document information. You must use the same asset ID, file size, and checksum as those used when uploading the chunks.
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
            temp_model = main_models.CompleteProtectedOriginalUploadRequestBody()
            self.body = temp_model.from_map(m.get('body'))

        return self

class CompleteProtectedOriginalUploadRequestBody(DaraModel):
    def __init__(
        self,
        file_name: str = None,
        file_sha_256: str = None,
        file_size: int = None,
    ):
        # The name and supported extension of the original document.
        # 
        # This parameter is required.
        self.file_name = file_name
        # The SHA-256 hash of the raw bytes of the complete file, represented as a 64-character lowercase hexadecimal string.
        # 
        # This parameter is required.
        self.file_sha_256 = file_sha_256
        # The total number of bytes after decoding. Valid values: 1 to 52428800.
        # 
        # This parameter is required.
        self.file_size = file_size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.file_name is not None:
            result['fileName'] = self.file_name

        if self.file_sha_256 is not None:
            result['fileSha256'] = self.file_sha_256

        if self.file_size is not None:
            result['fileSize'] = self.file_size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')

        if m.get('fileSha256') is not None:
            self.file_sha_256 = m.get('fileSha256')

        if m.get('fileSize') is not None:
            self.file_size = m.get('fileSize')

        return self

