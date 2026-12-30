# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from darabonba.model import DaraModel

class CreateDashboardSourceUploadResponseBody(DaraModel):
    def __init__(
        self,
        expires_at: int = None,
        form_fields: Dict[str, str] = None,
        request_id: str = None,
        upload_id: str = None,
        upload_url: str = None,
    ):
        # The expiration time of the upload ticket and the signed form. The value is a UNIX timestamp in milliseconds. The ticket is valid for 15 minutes from the time of creation. If you submit a request after the ticket expires, the 410 SourceUpload.Expired error is returned.
        self.expires_at = expires_at
        # The key-value pairs of the signed fields required for form upload. When you submit the upload request, these fields must be placed before the file field. Keep them secure to prevent leakage.
        self.form_fields = form_fields
        # The unique identity of the request. This ID is used for Tracing Analysis and troubleshooting.
        self.request_id = request_id
        # The ID of the signed temporary upload ticket. After the upload is complete, pass this ID as is to the SourceUploadId parameter of CreateDashboard or UpdateDashboard.
        self.upload_id = upload_id
        # The OSS URL that receives the multipart/form-data POST upload request.
        self.upload_url = upload_url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.expires_at is not None:
            result['ExpiresAt'] = self.expires_at

        if self.form_fields is not None:
            result['FormFields'] = self.form_fields

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.upload_id is not None:
            result['UploadId'] = self.upload_id

        if self.upload_url is not None:
            result['UploadUrl'] = self.upload_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ExpiresAt') is not None:
            self.expires_at = m.get('ExpiresAt')

        if m.get('FormFields') is not None:
            self.form_fields = m.get('FormFields')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('UploadId') is not None:
            self.upload_id = m.get('UploadId')

        if m.get('UploadUrl') is not None:
            self.upload_url = m.get('UploadUrl')

        return self

