# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetSyntheticFileUploadURLResponseBody(DaraModel):
    def __init__(
        self,
        file_name: str = None,
        request_id: str = None,
        upload_url: str = None,
    ):
        # The file name corresponding to the upload URL. If a non-empty file name is provided, the server removes the extension and appends a UUID and a millisecond timestamp to generate this name.
        self.file_name = file_name
        # Id of the request
        self.request_id = request_id
        # The OSS pre-signed URL used to upload the file. The URL is valid for 900 seconds. Use the `PUT` method to upload the file and set `Content-Type` to `application/x-www-form-urlencoded`. The example omits signature parameters. Use the complete temporary URL returned by the API operation for actual uploads.
        self.upload_url = upload_url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.file_name is not None:
            result['FileName'] = self.file_name

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.upload_url is not None:
            result['UploadURL'] = self.upload_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FileName') is not None:
            self.file_name = m.get('FileName')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('UploadURL') is not None:
            self.upload_url = m.get('UploadURL')

        return self

