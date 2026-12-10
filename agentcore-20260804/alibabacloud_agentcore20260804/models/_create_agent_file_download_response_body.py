# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class CreateAgentFileDownloadResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.CreateAgentFileDownloadResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The business result code.
        self.code = code
        # The business result of the agent file download request.
        self.data = data
        # The HTTP status code returned by the operation.
        self.http_status_code = http_status_code
        # The result description of the call.
        self.message = message
        # The unique identifier of the request, which can be used to locate the call record.
        self.request_id = request_id
        # Indicates whether the call was successful.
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
            temp_model = main_models.CreateAgentFileDownloadResponseBodyData()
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

class CreateAgentFileDownloadResponseBodyData(DaraModel):
    def __init__(
        self,
        download: main_models.CreateAgentFileDownloadResponseBodyDataDownload = None,
        mode: str = None,
        task_id: str = None,
    ):
        # The information about the downloadable file or archive, including the temporary URL, file name, size, and expiration time.
        self.download = download
        # The download mode. DIRECT indicates that the download URL is returned directly for a single file. TASK indicates that an archive task is returned for packaged downloads.
        self.mode = mode
        # The ID of the asynchronous task. You can call the GetAgentFileTask operation in the same file space to query the progress and result.
        self.task_id = task_id

    def validate(self):
        if self.download:
            self.download.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.download is not None:
            result['download'] = self.download.to_map()

        if self.mode is not None:
            result['mode'] = self.mode

        if self.task_id is not None:
            result['taskId'] = self.task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('download') is not None:
            temp_model = main_models.CreateAgentFileDownloadResponseBodyDataDownload()
            self.download = temp_model.from_map(m.get('download'))

        if m.get('mode') is not None:
            self.mode = m.get('mode')

        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')

        return self

class CreateAgentFileDownloadResponseBodyDataDownload(DaraModel):
    def __init__(
        self,
        expires_at: str = None,
        name: str = None,
        size_bytes: int = None,
        url: str = None,
    ):
        # The expiration time of the session or temporary URL, in RFC 3339 format.
        self.expires_at = expires_at
        # The recommended file name for the download.
        self.name = name
        # The size of the file, in bytes.
        self.size_bytes = size_bytes
        # The short-term download URL of the file or archive.
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.expires_at is not None:
            result['expiresAt'] = self.expires_at

        if self.name is not None:
            result['name'] = self.name

        if self.size_bytes is not None:
            result['sizeBytes'] = self.size_bytes

        if self.url is not None:
            result['url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('expiresAt') is not None:
            self.expires_at = m.get('expiresAt')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('sizeBytes') is not None:
            self.size_bytes = m.get('sizeBytes')

        if m.get('url') is not None:
            self.url = m.get('url')

        return self

