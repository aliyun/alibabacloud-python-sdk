# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateOssUploadRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        file_ext: str = None,
        file_name: str = None,
        file_type: str = None,
    ):
        # The client token that is used to ensure idempotence. Keep the same value for retries of the same logical request, and use a new value for a new request. The value can be up to 128 characters in length.
        self.client_token = client_token
        # The file name extension, such as `.png` or `.mp4`.
        # 
        # This parameter is required.
        self.file_ext = file_ext
        # The name of the file to be uploaded. The value can be up to 256 characters in length.
        # 
        # This parameter is required.
        self.file_name = file_name
        # The business purpose tag of the file. The value must be 1 to 64 characters in length.
        # 
        # This parameter is required.
        self.file_type = file_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.file_ext is not None:
            result['FileExt'] = self.file_ext

        if self.file_name is not None:
            result['FileName'] = self.file_name

        if self.file_type is not None:
            result['FileType'] = self.file_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('FileExt') is not None:
            self.file_ext = m.get('FileExt')

        if m.get('FileName') is not None:
            self.file_name = m.get('FileName')

        if m.get('FileType') is not None:
            self.file_type = m.get('FileType')

        return self

