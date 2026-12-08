# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateWatermarkEmbedTaskRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        file_type: str = None,
        file_url: str = None,
        level: str = None,
        reserved: str = None,
        watermark_content: str = None,
    ):
        # The reserved idempotency field, which is currently not supported. Passing this field does not cause an error, but it does not take effect for idempotency.
        self.client_token = client_token
        # The file type. Valid values: image, video, and audio. The value must match the actual file type. When the input is an audio file, the output is always in WAV format.
        # 
        # This parameter is required.
        self.file_type = file_type
        # The URL of the file to be processed. The URL must be publicly accessible. Provide a presigned URL of an Alibaba Cloud OSS object in the same region as the called site (Hangzhou site -> regions in the Chinese mainland, Singapore site -> ap-southeast-1). For more information, see the request description.
        self.file_url = file_url
        # The embedding strength. Valid values: integers from 0 to 3. A higher strength indicates better robustness but lower visual quality.
        # 
        # This parameter is required.
        self.level = level
        # The reserved field, which currently has no valid values. Do not pass this field when calling the operation.
        self.reserved = reserved
        # The content of the watermark. This text can be restored from the embedded output by calling the extraction operation.
        # 
        # This parameter is required.
        self.watermark_content = watermark_content

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.file_type is not None:
            result['FileType'] = self.file_type

        if self.file_url is not None:
            result['FileUrl'] = self.file_url

        if self.level is not None:
            result['Level'] = self.level

        if self.reserved is not None:
            result['Reserved'] = self.reserved

        if self.watermark_content is not None:
            result['WatermarkContent'] = self.watermark_content

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('FileType') is not None:
            self.file_type = m.get('FileType')

        if m.get('FileUrl') is not None:
            self.file_url = m.get('FileUrl')

        if m.get('Level') is not None:
            self.level = m.get('Level')

        if m.get('Reserved') is not None:
            self.reserved = m.get('Reserved')

        if m.get('WatermarkContent') is not None:
            self.watermark_content = m.get('WatermarkContent')

        return self

