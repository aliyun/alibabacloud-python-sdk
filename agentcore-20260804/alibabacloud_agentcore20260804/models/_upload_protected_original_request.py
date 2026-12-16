# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class UploadProtectedOriginalRequest(DaraModel):
    def __init__(
        self,
        body: main_models.UploadProtectedOriginalRequestBody = None,
    ):
        # The content is transmitted in Base64 encoding. The decoded original file size ranges from 1 byte to 8 MiB.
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
            temp_model = main_models.UploadProtectedOriginalRequestBody()
            self.body = temp_model.from_map(m.get('body'))

        return self

class UploadProtectedOriginalRequestBody(DaraModel):
    def __init__(
        self,
        content_base_64: str = None,
        file_name: str = None,
    ):
        # The standard Base64 encoding of the original bytes of the file.
        # 
        # This parameter is required.
        self.content_base_64 = content_base_64
        # The name and supported extension of the original document.
        # 
        # This parameter is required.
        self.file_name = file_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content_base_64 is not None:
            result['contentBase64'] = self.content_base_64

        if self.file_name is not None:
            result['fileName'] = self.file_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('contentBase64') is not None:
            self.content_base_64 = m.get('contentBase64')

        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')

        return self

