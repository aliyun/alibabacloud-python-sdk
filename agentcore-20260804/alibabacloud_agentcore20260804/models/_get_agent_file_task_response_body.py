# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class GetAgentFileTaskResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.GetAgentFileTaskResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The business result code.
        self.code = code
        # The business result of querying the agent file task.
        self.data = data
        # The HTTP status code returned by the operation.
        self.http_status_code = http_status_code
        # The result message of the call.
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
            temp_model = main_models.GetAgentFileTaskResponseBodyData()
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

class GetAgentFileTaskResponseBodyData(DaraModel):
    def __init__(
        self,
        download: main_models.GetAgentFileTaskResponseBodyDataDownload = None,
        error_code: str = None,
        published_bytes: int = None,
        results: List[main_models.GetAgentFileTaskResponseBodyDataResults] = None,
        state: str = None,
        task_id: str = None,
        task_type: str = None,
        total_bytes: int = None,
        upload_id: str = None,
    ):
        # The information about the downloadable file or archive, including the temporary URL, file name, size, and expiration time.
        self.download = download
        # The business error code returned when the task fails.
        self.error_code = error_code
        # The number of bytes published to the destination space. This parameter is empty when the progress is unknown.
        self.published_bytes = published_bytes
        # The list of deletion results returned for the selected items.
        self.results = results
        # The execution status of the current task.
        self.state = state
        # The ID of the asynchronous task. Call GetAgentFileTask in the same file space to query the progress and results.
        self.task_id = task_id
        # The task type, which is used to distinguish between file upload, archive download, and recursive deletion.
        self.task_type = task_type
        # The total number of bytes of the files in the upload task.
        self.total_bytes = total_bytes
        # The upload session ID of a single file, which is used to commit and publish or stop the upload.
        self.upload_id = upload_id

    def validate(self):
        if self.download:
            self.download.validate()
        if self.results:
            for v1 in self.results:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.download is not None:
            result['download'] = self.download.to_map()

        if self.error_code is not None:
            result['errorCode'] = self.error_code

        if self.published_bytes is not None:
            result['publishedBytes'] = self.published_bytes

        result['results'] = []
        if self.results is not None:
            for k1 in self.results:
                result['results'].append(k1.to_map() if k1 else None)

        if self.state is not None:
            result['state'] = self.state

        if self.task_id is not None:
            result['taskId'] = self.task_id

        if self.task_type is not None:
            result['taskType'] = self.task_type

        if self.total_bytes is not None:
            result['totalBytes'] = self.total_bytes

        if self.upload_id is not None:
            result['uploadId'] = self.upload_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('download') is not None:
            temp_model = main_models.GetAgentFileTaskResponseBodyDataDownload()
            self.download = temp_model.from_map(m.get('download'))

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('publishedBytes') is not None:
            self.published_bytes = m.get('publishedBytes')

        self.results = []
        if m.get('results') is not None:
            for k1 in m.get('results'):
                temp_model = main_models.GetAgentFileTaskResponseBodyDataResults()
                self.results.append(temp_model.from_map(k1))

        if m.get('state') is not None:
            self.state = m.get('state')

        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')

        if m.get('taskType') is not None:
            self.task_type = m.get('taskType')

        if m.get('totalBytes') is not None:
            self.total_bytes = m.get('totalBytes')

        if m.get('uploadId') is not None:
            self.upload_id = m.get('uploadId')

        return self

class GetAgentFileTaskResponseBodyDataResults(DaraModel):
    def __init__(
        self,
        code: str = None,
        failed_paths: List[str] = None,
        path: str = None,
        status: str = None,
    ):
        # The business error code returned when the deletion of the item fails.
        self.code = code
        # The list of paths that failed to be deleted during recursive deletion.
        self.failed_paths = failed_paths
        # The path of the item in the selected file space. Directory paths end with a forward slash (/).
        self.path = path
        # The deletion result status of a single item.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.failed_paths is not None:
            result['failedPaths'] = self.failed_paths

        if self.path is not None:
            result['path'] = self.path

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('failedPaths') is not None:
            self.failed_paths = m.get('failedPaths')

        if m.get('path') is not None:
            self.path = m.get('path')

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

class GetAgentFileTaskResponseBodyDataDownload(DaraModel):
    def __init__(
        self,
        expires_at: str = None,
        name: str = None,
        size_bytes: int = None,
        url: str = None,
    ):
        # The expiration time of the session or temporary URL, in RFC 3339 format.
        self.expires_at = expires_at
        # The recommended file name for downloading.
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

