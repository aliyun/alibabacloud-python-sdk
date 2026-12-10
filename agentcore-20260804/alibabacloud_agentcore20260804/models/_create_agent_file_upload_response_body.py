# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class CreateAgentFileUploadResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.CreateAgentFileUploadResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The business result code.
        self.code = code
        # The business result of the agent file upload request.
        self.data = data
        # The HTTP status code returned by the operation.
        self.http_status_code = http_status_code
        # The result message of the call.
        self.message = message
        # The unique identifier of the request, which can be used to locate the call record.
        self.request_id = request_id
        # Indicates whether the call is successful.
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
            temp_model = main_models.CreateAgentFileUploadResponseBodyData()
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

class CreateAgentFileUploadResponseBodyData(DaraModel):
    def __init__(
        self,
        files: List[main_models.CreateAgentFileUploadResponseBodyDataFiles] = None,
    ):
        # The upload sessions returned for each file, corresponding to the clientFileId in the request.
        self.files = files

    def validate(self):
        if self.files:
            for v1 in self.files:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['files'] = []
        if self.files is not None:
            for k1 in self.files:
                result['files'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.files = []
        if m.get('files') is not None:
            for k1 in m.get('files'):
                temp_model = main_models.CreateAgentFileUploadResponseBodyDataFiles()
                self.files.append(temp_model.from_map(k1))

        return self

class CreateAgentFileUploadResponseBodyDataFiles(DaraModel):
    def __init__(
        self,
        client_file_id: str = None,
        expires_at: str = None,
        staging: main_models.CreateAgentFileUploadResponseBodyDataFilesStaging = None,
        state: str = None,
        task_id: str = None,
        upload_id: str = None,
    ):
        # The unique identifier assigned to the file by the caller in this batch upload, used to match the returned upload session.
        self.client_file_id = client_file_id
        # The expiration time of the session or temporary address, in RFC 3339 format.
        self.expires_at = expires_at
        # The temporary direct upload information for the current file, including the address, request method, request headers, and commit credentials.
        self.staging = staging
        # The state of the current file upload session.
        self.state = state
        # The asynchronous task ID. Call GetAgentFileTask in the same file space to query the progress and result.
        self.task_id = task_id
        # The upload session ID of a single file, which is used to submit, publish, or stop the upload.
        self.upload_id = upload_id

    def validate(self):
        if self.staging:
            self.staging.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_file_id is not None:
            result['clientFileId'] = self.client_file_id

        if self.expires_at is not None:
            result['expiresAt'] = self.expires_at

        if self.staging is not None:
            result['staging'] = self.staging.to_map()

        if self.state is not None:
            result['state'] = self.state

        if self.task_id is not None:
            result['taskId'] = self.task_id

        if self.upload_id is not None:
            result['uploadId'] = self.upload_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('clientFileId') is not None:
            self.client_file_id = m.get('clientFileId')

        if m.get('expiresAt') is not None:
            self.expires_at = m.get('expiresAt')

        if m.get('staging') is not None:
            temp_model = main_models.CreateAgentFileUploadResponseBodyDataFilesStaging()
            self.staging = temp_model.from_map(m.get('staging'))

        if m.get('state') is not None:
            self.state = m.get('state')

        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')

        if m.get('uploadId') is not None:
            self.upload_id = m.get('uploadId')

        return self

class CreateAgentFileUploadResponseBodyDataFilesStaging(DaraModel):
    def __init__(
        self,
        channel: str = None,
        expires_at: str = None,
        headers: Dict[str, str] = None,
        max_size: int = None,
        receipt: str = None,
        upload_method: str = None,
        upload_url: str = None,
    ):
        # The channel identifier used for staging upload.
        self.channel = channel
        # The expiration time of the session or temporary address, in RFC 3339 format.
        self.expires_at = expires_at
        # The request header key-value pairs that must be carried as-is during direct upload.
        self.headers = headers
        # The maximum number of bytes allowed for this staging upload.
        self.max_size = max_size
        # The staging credential for the current upload session. Pass it back as-is when submitting for publication after the file is directly uploaded.
        self.receipt = receipt
        # The HTTP method used for direct upload, subject to the return value of this session.
        self.upload_method = upload_method
        # The short-term upload URL for the current file, which must be used before expiration.
        self.upload_url = upload_url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.channel is not None:
            result['channel'] = self.channel

        if self.expires_at is not None:
            result['expiresAt'] = self.expires_at

        if self.headers is not None:
            result['headers'] = self.headers

        if self.max_size is not None:
            result['maxSize'] = self.max_size

        if self.receipt is not None:
            result['receipt'] = self.receipt

        if self.upload_method is not None:
            result['uploadMethod'] = self.upload_method

        if self.upload_url is not None:
            result['uploadUrl'] = self.upload_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('channel') is not None:
            self.channel = m.get('channel')

        if m.get('expiresAt') is not None:
            self.expires_at = m.get('expiresAt')

        if m.get('headers') is not None:
            self.headers = m.get('headers')

        if m.get('maxSize') is not None:
            self.max_size = m.get('maxSize')

        if m.get('receipt') is not None:
            self.receipt = m.get('receipt')

        if m.get('uploadMethod') is not None:
            self.upload_method = m.get('uploadMethod')

        if m.get('uploadUrl') is not None:
            self.upload_url = m.get('uploadUrl')

        return self

