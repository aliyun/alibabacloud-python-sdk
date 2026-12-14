# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_openagent20260801 import models as main_models
from darabonba.model import DaraModel

class GetJobWorkspaceFileUrlResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetJobWorkspaceFileUrlResponseBodyData = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The download link information for the scheduled job artifact file.
        # 
        # This parameter is required.
        self.data = data
        # The request ID, which is used to locate and troubleshoot issues.
        # 
        # This parameter is required.
        self.request_id = request_id
        # Indicates whether the request is successful. A value of true indicates success.
        # 
        # This parameter is required.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.success is not None:
            result['success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = main_models.GetJobWorkspaceFileUrlResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        return self

class GetJobWorkspaceFileUrlResponseBodyData(DaraModel):
    def __init__(
        self,
        download_url: str = None,
        expires_at: str = None,
        path: str = None,
    ):
        # The temporary HTTPS download URL of the file. You can use an HTTP GET request to download the file content.
        # 
        # This parameter is required.
        self.download_url = download_url
        # The expiration time of the credential or download link, in ISO 8601 format (UTC).
        # 
        # This parameter is required.
        self.expires_at = expires_at
        # The relative path of the file in the workspace.
        # 
        # This parameter is required.
        self.path = path

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.download_url is not None:
            result['downloadUrl'] = self.download_url

        if self.expires_at is not None:
            result['expiresAt'] = self.expires_at

        if self.path is not None:
            result['path'] = self.path

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('downloadUrl') is not None:
            self.download_url = m.get('downloadUrl')

        if m.get('expiresAt') is not None:
            self.expires_at = m.get('expiresAt')

        if m.get('path') is not None:
            self.path = m.get('path')

        return self

